"""Aktionen der Knöpfe im Reiter „Verweise“: öffnet die Dialoge und ruft die Befehle des Farmworks auf (Beschriftung, Verzeichnisse, Textmarke, Querverweis,
Index, Noten, Quellen, Zitat)."""
from __future__ import annotations

import os

from PySide6.QtWidgets import QMessageBox

from writer.anbindung import open_filter, zitierweisen_namen
from vcl.oberflaeche.widgets.bausteine.abstaende import INDEX_HINWEIS_MS
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument import Dateifenster, EingabeFenster
from vcl.oberflaeche.widgets.dialoge.verweise import BeschriftungDialog
from vcl.oberflaeche.widgets.dialoge.verweise import IndexeintragDialog
from vcl.oberflaeche.widgets.dialoge.verweise import IndizesDialog
from vcl.oberflaeche.widgets.dialoge.verweise import QuerverweisDialog
from vcl.oberflaeche.widgets.dialoge.verweise import QuelleDialog
from vcl.oberflaeche.widgets.dialoge.verweise import QuellenDialog
from vcl.oberflaeche.widgets.dialoge.verweise import TextmarkeDialog


class VerweiseAktionen:
    # ---- Beschriftungen, Textmarken, Querverweise, Index, Zitate -------------------------------------------------------
    """Bedienaktionen des Reiters „Verweise“."""
    def beschriftung(self, k=None):
        """Fenster „Beschriftung“: die Nummer steht schon im Feld („Tabelle 1“), dahinter schreibt man weiter. Eigene Bezeichnungen
        merkt sich Lunivo in den Einstellungen."""
        fw = self._vw()
        if fw is None:
            return
        start = fw.beschriftung_vorbereiten()
        d = BeschriftungDialog(self.w, list(start.eigene), fw.naechste_nummer, objekt=start.objekt, label=start.label)
        ok = d.exec()
        if tuple(d.eigene) != start.eigene:
            fw.eigene_beschriftungen_speichern(d.eigene)
        if ok:
            r = d.ergebnis()
            fw.beschriftung_einfuegen(r["label"], r["oben"], r["nach"], r["ohne"], r["zahl"], r["dicht"], *r["kapitel"])

    def _verzeichnis(self, art, titel, leer):
        """Verzeichnis einfügen."""
        fw = self._vw()
        if fw is not None and fw.verzeichnis_einfuegen(art) == 0:
            QMessageBox.information(self.w, titel, leer)

    def abbildungsverzeichnis(self, k=None):
        """Bedienaktion »abbildungsverzeichnis«."""
        self._verzeichnis("abb", _t("verweise.abb.titel"), _t("verweise.abb.leer"))

    def stichwortverzeichnis(self, k=None):
        """Fenster „Indizes“: „OK“ setzt das Stichwortverzeichnis mit den Einstellungen (ein vorhandenes wird neu geschrieben), ohne markierte
        Stichwörter ein Hinweis; „Eintrag festlegen…“ öffnet „Indexeintrag festlegen“, „Automatisch markieren…“ markiert nach einer
        Konkordanzdatei."""
        fw = self._vw()
        if fw is None:
            return
        d = IndizesDialog(self.w, dict(fw.index_optionen()), fw.index_vorschau)
        d.automatisch.connect(lambda: self._index_automatisch(d, fw))
        if d.exec():
            if fw.verzeichnis_einfuegen("index", d.ergebnis()) == 0:
                m = d.daten["meldungen"]
                QMessageBox.information(self.w, _t(m["leer_titel"]), _t(m["leer"]))
        elif d.eintrag_festlegen:
            self.indexEintrag()

    def literaturverzeichnis(self, k=None):
        """Bedienaktion »literaturverzeichnis«."""
        self._verzeichnis("lit", _t("verweise.lit.titel"), _t("verweise.lit.leer"))

    def textmarke(self, k=None):
        """Bedienaktion »textmarke«."""
        fw = self._vw()
        if fw is not None:
            TextmarkeDialog(self.w, fw).exec()

    def querverweis(self, k=None):
        """Fenster „Querverweis“: „Einfügen“ setzt den Verweis an die Schreibmarke, das Fenster bleibt offen."""
        fw = self._vw()
        if fw is None:
            return
        d = QuerverweisDialog(self.w, fw.querverweis_ziele())
        d.einfuegen.connect(lambda ziel, wie, link, oben_unten: fw.querverweis_einfuegen(ziel, wie, link, oben_unten))
        d.exec()

    def indexEintrag(self, k=None):
        """Fenster „Indexeintrag festlegen“: „Markieren“ setzt den Eintrag an die Markierung, „Alles markieren“ an jede Stelle
        mit demselben Text; das Fenster bleibt offen, bis „Schließen“."""
        fw = self._vw()
        if fw is None:
            return
        start = fw.index_vorbereiten()
        d = IndexeintragDialog(self.w, start.vorschlag, list(start.marken), start.auswahl)
        d.markieren.connect(lambda eintrag, alle: fw.index_markieren(eintrag, alle))
        d.exec()

    def _index_automatisch(self, d, fw) -> None:
        """Konkordanzdatei wählen und ihre Stichwörter überall im Dokument markieren lassen; das Ergebnis steht in der Statusleiste."""
        m = d.daten["meldungen"]
        pfad, _filter = Dateifenster.getOpenFileName(d, _t(m["datei_titel"]), self.w.settings.get("last_dir", os.path.expanduser("~")), open_filter())
        if not pfad:
            return
        try:
            n = fw.index_automatisch(pfad)
        except Exception as e:                                  # unlesbare Datei: melden, nicht abbrechen
            QMessageBox.warning(d, _t(m["unlesbar_titel"]), _t(m["unlesbar"]).format(os.path.basename(pfad), e))
            return
        self.w.statusBar().showMessage(_t(m["markiert"]).format(n) if n else _t(m["keine"]), INDEX_HINWEIS_MS)

    def indexAktualisieren(self, k=None):
        """Bedienaktion »index Aktualisieren«."""
        fw = self._vw()
        if fw is not None:
            fw.verzeichnis_aktualisieren("index", _t("verweise.index_fehlt"))

    def inhaltsverzeichnisAktualisieren(self, k=None):
        """Bedienaktion »inhaltsverzeichnis Aktualisieren«."""
        fw = self._vw()
        if fw is not None:
            fw.verzeichnis_aktualisieren("toc", _t("verweise.toc_fehlt"))

    def inhaltsEbene(self, k=None, ebene: int = 0):
        """Bedienaktion »inhalts Ebene«."""
        e = self.ed
        if e is not None:                                   # Formatvorlage anwenden: noch über den Editor (Katalog der Vorlagen liegt dort)
            e.formatvorlage_anwenden(_t("verweise.vorlage_ebene").format(ebene) if ebene else _t("verweise.vorlage_text"))

    # ---- Fuß- und Endnoten einzeln durchgehen -----------------------------------------------------------------------------
    def _note_gehe(self, delta, art, titel):
        """Zur nächsten Note springen."""
        fw = self._vw()
        if fw is not None:
            fw.note_springen(delta, art, titel)

    def fussnoteZurueck(self, k=None):
        """Bedienaktion »fussnote Zurueck«."""
        self._note_gehe(-1, "f", _t("verweise.fussnoten"))

    def fussnoteWeiter(self, k=None):
        """Bedienaktion »fussnote Weiter«."""
        self._note_gehe(1, "f", _t("verweise.fussnoten"))

    def endnoteZurueck(self, k=None):
        """Bedienaktion »endnote Zurueck«."""
        self._note_gehe(-1, "e", _t("verweise.endnoten"))

    def endnoteWeiter(self, k=None):
        """Bedienaktion »endnote Weiter«."""
        self._note_gehe(1, "e", _t("verweise.endnoten"))

    # ---- Quellen und Zitate -----------------------------------------------------------------------------------------------
    def quelleNeu(self, k=None):
        """Bedienaktion »quelle Neu«."""
        fw = self._vw()
        if fw is None:
            return
        d = QuelleDialog(self.w)
        if d.exec():
            fw.quelle_neu(**d.ergebnis())

    def quellenVerwalten(self, k=None):
        """Bedienaktion »quellen Verwalten«."""
        fw = self._vw()
        if fw is not None:
            QuellenDialog(self.w, fw).exec()

    def zitat(self, k=None):
        """Bedienaktion »zitat«."""
        fw = self._vw()
        if fw is None:
            return
        quellen = fw.quellen()
        if not quellen:
            QMessageBox.information(self.w, _t("verweise.zitat.titel"), _t("verweise.zitat.keine"))
            return
        namen = [fw.quelle_beschreibung(q.tag) for q in quellen]
        n, ok = EingabeFenster.getItem(self.w, _t("verweise.zitat.einfuegen"), _t("verweise.zitat.quelle"), namen, 0, False)
        if ok:
            fw.zitat_einfuegen(quellen[namen.index(n)].tag)

    def zitierweise(self, k=None):
        """Bedienaktion »zitierweise«."""
        fw = self._vw()
        if fw is None:
            return
        weisen = list(zitierweisen_namen())
        n, ok = EingabeFenster.getItem(self.w, _t("verweise.zitierweise"), _t("verweise.zitierweise_feld"), weisen, weisen.index(fw.zitierweise()) if fw.zitierweise() in weisen else 0, False)
        if ok:
            fw.zitierweise_setzen(n)
