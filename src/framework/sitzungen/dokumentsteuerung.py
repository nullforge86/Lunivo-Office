"""Sitzung: offene Dokumente und das aktive Dokument. Nach außen gibt es nur Nummern (``int``) der Dokumente, nie Kern-Objekte.

Das Framework erzeugt und besitzt die Bearbeitungssitzungen (je Kennung ein privater Datensatz aus Bearbeitungssitzung, Meta und Seite).
Die Qt-freien Teile von ``anwendung.py`` und ``dokument_verwaltung.py`` kommen schrittweise hierher (Übergang: ``NOCH_NICHT_UMGESTELLT``)."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType

from core.bearbeitung.sitzung import Bearbeitungssitzung
from core.dokument import neues_dokument
from core.dokument.austausch import DocumentIOError, PasswortNoetig
from core.aenderungsverfolgung.vergleich import STANDARD as _MARKUP_STANDARD
from core.formatvorlagen import eingebaute_vorlagen
from framework.dokumentverwaltung.dateizugriff import lade_modell
from framework.schnittstellen.datentypen import Art, Ereignis
from framework.schnittstellen.datentypen import Geoeffnet
from framework.ereignisse import melder
from framework.schnittstellen.datentypen import Dateifehler, KennwortNoetig


ANZEIGE = "anzeige_geaendert"            # Markup oder Verfolgen umgeschaltet: die Oberfläche zeigt den neuen Zustand


@dataclass
class _Datensatz:
    """Eine offene Sitzung mit ihren Zusatzangaben."""
    sitzung: Bearbeitungssitzung
    meta: dict
    page: object
    bearbeiter: str = ""                 # Name für nachverfolgte Änderungen und Kommentare
    nur_lesen: bool = False
    layout_optionen: dict = field(default_factory=dict)
    markup: bool = True                  # Kommentare und Änderungen zeigen (Überprüfen ▸ Markup)
    markup_filter: dict = field(default_factory=lambda: dict(_MARKUP_STANDARD))   # Ansichtsoptionen des Layouts (Lesehilfe, Web-Layout): Seitenzahlen wie in der Ansicht
    neben: bool = False                  # Nebendokument (Vorschau, Druckkopie): hat eine Kennung, ist aber kein offenes Dokument des Fensters
    ansichtslayout: object | None = None  # das gesetzte Dokument der Ansicht (``framework.befehle.ansicht.layout``); entsteht beim ersten Zugriff


class Sitzung:
    """Verwaltet alle offenen Dokumente: Anlegen, Öffnen, Aktivieren, Schließen und Zustände wie Markup und Nur-Lesen."""
    def __init__(self) -> None:
        """Leere Verwaltung ohne offene Dokumente anlegen."""
        self._sitzungen: dict[int, _Datensatz] = {}             # privat: Kern-Dokumente bleiben im Framework
        self._aktiv: int | None = None
        self._naechste = 1

    def neu(self, grundschrift: tuple[str, float] | None = None) -> int:
        """Neues leeres Dokument anlegen; liefert seine Kennung."""
        dokument = neues_dokument()
        if grundschrift is not None:
            dokument.standardformat = {"schrift": grundschrift[0], "groesse_pt": float(grundschrift[1])}
        meta = {"kommentare": {}, "noten": {"f": {}, "e": {}}, "quellen": [], "zitierweise": "APA"}
        return self._anlegen(dokument, meta, None)

    def oeffnen_datei(self, pfad: str, kennwort: str | None = None) -> Geoeffnet:
        """Datei öffnen, gegebenenfalls mit Kennwort."""
        try:
            geladen = lade_modell(pfad, kennwort)
        except PasswortNoetig as e:                             # Fehler des Kerns bleiben im Framework: hinaus gehen eigene Fehlertypen
            raise KennwortNoetig(e.falsch) from None
        except DocumentIOError as e:
            raise Dateifehler(str(e)) from None
        hinweise = tuple(getattr(geladen.report, "warnings", ()) or ())
        return Geoeffnet(self._anlegen(geladen.document, dict(geladen.meta), geladen.page), hinweise)

    def _anlegen(self, dokument, meta: dict, page: object) -> int:
        """Dokument mit eingebauten Vorlagen als Sitzung anlegen."""
        for name, vorlage in eingebaute_vorlagen().items():
            dokument.vorlagen.setdefault(name, vorlage)
        nummer = self._naechste
        self._naechste += 1
        self._sitzungen[nummer] = _Datensatz(Bearbeitungssitzung(dokument), meta, page)
        self._sitzungen[nummer].sitzung.bei_ablehnung = lambda text, nr=nummer: melder.melden(
            Ereignis(Art.MELDUNG, text, {"kennung": nr, "dauer_ms": 5000}))
        self._aktiv = nummer
        melder.melden(Ereignis(Art.GEAENDERT, "dokument_geoeffnet", {"nummer": nummer}))
        return nummer

    def _neben(self, dokument) -> int:
        """Ein Nebendokument anlegen (abgeleitete Fassung für Vorschau oder Ausgabe): bekommt eine Kennung, wird aber weder aktiv noch als offenes
        Dokument geführt und meldet nichts."""
        nummer = self._naechste
        self._naechste += 1
        self._sitzungen[nummer] = _Datensatz(Bearbeitungssitzung(dokument), {}, None, neben=True)
        return nummer

    def neben_schliessen(self, nummer: int) -> None:
        """Ein Nebendokument wieder freigeben (ein offenes Dokument bleibt unberührt)."""
        satz = self._sitzungen.get(nummer)
        if satz is not None and satz.neben:
            self._sitzungen.pop(nummer, None)

    def schliessen(self, nummer: int) -> None:
        """Dokument schließen."""
        self._sitzungen.pop(nummer, None)
        if self._aktiv == nummer:
            self._aktiv = next((n for n in reversed(self._sitzungen) if not self._sitzungen[n].neben), None)
        melder.melden(Ereignis(Art.GEAENDERT, "dokument_geschlossen", {"nummer": nummer}))

    def aktivieren(self, nummer: int) -> None:
        """Dokument zum aktiven machen."""
        if nummer in self._sitzungen:
            self._aktiv = nummer
            melder.melden(Ereignis(Art.GEAENDERT, "dokument_aktiv", {"nummer": nummer}))

    def bearbeiter_setzen(self, nummer: int, name: str) -> None:
        """Wer bearbeitet: steht an nachverfolgten Änderungen und Kommentaren."""
        if nummer in self._sitzungen:
            self._sitzungen[nummer].bearbeiter = name

    def nur_lesen_setzen(self, nummer: int, an: bool) -> None:
        """Schreibschutz des Dokuments: Änderungen über das Framework werden dann abgelehnt."""
        if nummer in self._sitzungen:
            self._sitzungen[nummer].nur_lesen = bool(an)

    def markup_setzen(self, nummer: int, an: bool) -> None:
        """Markup zeigen oder ausblenden; meldet ``anzeige_geaendert``, die Oberfläche zeichnet danach."""
        satz = self._sitzungen.get(nummer)
        if satz is not None and satz.markup != bool(an):
            satz.markup = bool(an)
            self.anzeige_melden(nummer)

    def markup_an(self, nummer: int) -> bool:
        """Wahr, wenn für das Dokument die Markierungen angezeigt werden."""
        satz = self._sitzungen.get(nummer)
        return True if satz is None else satz.markup

    def markup_filter(self, nummer: int) -> Mapping[str, bool | str | frozenset[str] | None]:
        """Der Markup-Filter des Dokuments (unveränderliche Sicht; Bearbeiter als ``frozenset``)."""
        satz = self._sitzungen.get(nummer)
        f = dict(satz.markup_filter if satz is not None else _MARKUP_STANDARD)
        if f.get("bearbeiter") is not None:
            f["bearbeiter"] = frozenset(f["bearbeiter"])
        return MappingProxyType(f)

    def markup_filter_setzen(self, nummer: int, **werte) -> None:
        """Anzeigefilter der Markierungen für das Dokument ändern."""
        satz = self._sitzungen.get(nummer)
        if satz is not None:
            satz.markup_filter.update(werte)
            self.anzeige_melden(nummer)

    def anzeige_melden(self, nummer: int) -> None:
        """Etwas an der Anzeige des Dokuments hat sich geändert (Markup, Verfolgen) – ohne Änderung des Dokuments."""
        melder.melden(Ereignis(Art.GEAENDERT, ANZEIGE, {"kennung": nummer}))

    def ist_nur_lesen(self, nummer: int) -> bool:
        """Wahr, wenn das Dokument nur gelesen wird."""
        satz = self._sitzungen.get(nummer)
        return satz is not None and satz.nur_lesen

    def layout_option_setzen(self, nummer: int, name: str, wert: float | bool | None) -> None:
        """Eine Layout-Option der Ansicht (``buchstaben``, ``wort``, ``zeilenluft``, ``versteckt``, ``web``); ``None`` nimmt sie heraus."""
        satz = self._sitzungen.get(nummer)
        if satz is None:
            return
        if wert is None:
            satz.layout_optionen.pop(name, None)
        else:
            satz.layout_optionen[name] = wert

    @property
    def aktiv(self) -> int | None:
        """Kennung des aktiven Dokuments; ``None``, wenn keins offen ist."""
        return self._aktiv

    @property
    def offene(self) -> tuple[int, ...]:
        """Kennungen der offenen Dokumente (ohne Nebenfenster)."""
        return tuple(n for n, satz in self._sitzungen.items() if not satz.neben)


sitzung = Sitzung()
