"""Dokumentverwaltung ohne Oberfläche: Laden, Speichern, automatische Sicherung, Wiederherstellung, zuletzt benutzte Dateien.

Das Hauptfenster ruft diese Klasse auf und kümmert sich selbst nur um Dialoge (Kennwort, Fehlermeldungen, Hinweise).
"""
from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence

import os

from framework.dokumentverwaltung import dokumentpflege as wiederherstellung
from framework.schnittstellen import Einstellungen
from framework.schnittstellen.datentypen import JsonObjekt
from framework.befehle import datei as datei_einstellungen


class DocumentManager:
    def __init__(self, settings: Einstellungen):
        self.settings = settings

    # ---- Laden und Speichern -------------------------------------------------------------------------
    def laden(self, path: str, kennwort: str | None = None):
        """Liest eine Datei; Fehler (DocumentIOError, PasswortNoetig) gehen an den Aufrufer."""
        from framework.dokumentverwaltung.dateizugriff import lade_modell
        return lade_modell(path, kennwort)

    def meta_fuer_speichern(self, meta: JsonObjekt) -> JsonObjekt:
        """Dokument-Metadaten plus Einstellungen: Verfasser (Benutzername oder gelöscht). Liefert eine eigene Kopie."""
        m = dict(meta)
        m["bilder_komprimieren"] = datei_einstellungen.bilder_komprimieren(self.settings)
        m["kompat"] = datei_einstellungen.kompatibilitaet(self.settings)
        verfasser = datei_einstellungen.verfasser(self.settings)
        if verfasser is not None:
            m["author"] = verfasser
        return m

    def speichern_dokument(self, kennung: int, path: str, abschnitt: int, meta: Mapping, erwartet=None) -> tuple[str, ...]:
        """Schreibt das Dokument ``kennung`` nach ``path`` (mit der Seiteneinrichtung des Abschnitts ``abschnitt``); → Hinweise über nicht Übernommenes. ``erwartet``: der zuletzt gesehene ``stand`` der
        Zieldatei (siehe ``sicher_schreiben.schreiben``); ohne Angabe wird nicht verglichen. Lässt sich die Datei nicht schreiben (auch: sie wurde
        inzwischen von anderer Seite geändert), meldet das ``Dateifehler``."""
        from core.dokument import DocumentIOError
        from filter.speichern import dokument_daten
        from framework.dokumentverwaltung.dateizugriff import UNGEPRUEFT, dokumentdaten_schreiben
        from framework.schnittstellen import Dateifehler
        from framework.sitzungen.dokumentsteuerung import sitzung as _steuerung
        stand = erwartet[0] if erwartet is not None else UNGEPRUEFT
        try:
            dokument = _steuerung._sitzungen[kennung].sitzung.dokument
            seite = dokument.abschnitte[min(abschnitt, len(dokument.abschnitte) - 1)].seite
            daten, bericht, kennwort = dokument_daten(path, dokument, seite, dict(self.meta_fuer_speichern(dict(meta))))
            dokumentdaten_schreiben(path, daten, kennwort, erwartet=stand)
        except DocumentIOError as e:
            raise Dateifehler(str(e)) from None
        return tuple(bericht.warnings)

    # ---- Zuletzt benutzt -------------------------------------------------------------------------------
    def zuletzt(self) -> tuple[str, ...]:
        return self.settings.recent()

    def gelesen(self, path: str) -> None:
        datei_einstellungen.letzten_ordner_merken(self.settings, os.path.dirname(path))
        self.settings.add_recent(path)

    def vergessen(self, path: str) -> None:
        self.settings.remove_recent(path)

    # ---- Sicherung und Wiederherstellung ---------------------------------------------------------------
    def sichern(self, eintraege: Sequence[tuple[int, int, Mapping, str, str, str]]) -> None:
        """Automatische Sicherung der geänderten Dokumente: je Dokument (Kennung, Abschnitt der Schreibmarke, Metadaten, Sicherungsmarke,
        Pfad, Titel). Fehler stören die Arbeit nie."""
        if not datei_einstellungen.sicherung_aktiv(self.settings):
            return
        from framework.sitzungen.dokumentsteuerung import sitzung as _steuerung
        for kennung, abschnitt, meta, token, pfad, titel in eintraege:
            docx_path, _ = wiederherstellung.paths(token)
            try:
                modell = _steuerung._sitzungen[kennung].sitzung.dokument
                from filter.speichern import dokument_daten
                from framework.dokumentverwaltung.dateizugriff import dokumentdaten_schreiben
                daten, _bericht, kennwort = dokument_daten(docx_path, modell, modell.abschnitte[min(abschnitt, len(modell.abschnitte) - 1)].seite, dict(meta))
                dokumentdaten_schreiben(docx_path, daten, kennwort, sicherung=False)
                wiederherstellung.write_meta(token, pfad or "", titel)
                if datei_einstellungen.staende_sichern(self.settings):
                    wiederherstellung.zwischenstand(token, titel, datei_einstellungen.aufbewahrung_tage(self.settings))
            except Exception:
                pass

    def wiederherstellbar(self, offene_token: Collection[str]) -> tuple[wiederherstellung.RecoveryEntry, ...]:
        return wiederherstellung.pending(exclude=offene_token)

    def verwerfen(self, token) -> None:
        wiederherstellung.discard(token)
