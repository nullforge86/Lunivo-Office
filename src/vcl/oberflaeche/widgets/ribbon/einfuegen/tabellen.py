"""Einfügen ▸ Tabelle: Raster, Zeichnen, Radierer, Text ↔ Tabelle und die Klappe „Tabelle“."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.menues.auswahl import ZellenRaster
from vcl.oberflaeche.widgets.dialoge.einfuegen import TrennerDialog


class EinfuegenTabellen:
    """Befehle „Tabellen“ des Reiters „Einfügen“."""
    def tabelleRaster(self, k=None):
        """Bedienaktion »tabelle Raster«."""
        self.w.insert_table()

    def tabelleZeichnen(self, k=None):
        """Stift: Rechteck aufziehen, die Tabelle kommt dorthin (``tabellen_bedienung.py`` der Zeichenfläche); erneuter Klick oder Esc beendet."""
        if self.ed and not self.ed.nur_lesen():
            self.ts_zeichnen_vorbereiten()
            self.ed.ansicht.tabellen_modus_setzen(None if self.ed.ansicht.tabellen_modus == "stift" else "stift")

    def tabelleRadierer(self, k=None):
        """Radiergummi: Klick auf eine Zellenlinie verbindet die Zellen daneben (``tabellen_bedienung.py``); erneuter Klick oder Esc beendet."""
        if self.ed and not self.ed.nur_lesen() and self.ed.tabelle_an_marke() is not None:
            self.ts_zeichnen_vorbereiten()
            self.ed.ansicht.tabellen_modus_setzen(None if self.ed.ansicht.tabellen_modus == "radierer" else "radierer")

    def menue_tabelleKlappe(self):
        """Tabelle wie in der Vorlage: 10 × 10 Zellen (fügt an der Schreibmarke ein), darunter Einfügen, Zeichnen, Text ↔ Tabelle;
        was nicht passt, bleibt grau."""
        m = ZellenRaster(self.w, 10, 10)
        m.gewaehlt.connect(lambda z, s: self.ed and self.ed.tabelle_einfuegen(z, s))
        m.addSeparator()
        m.eintrag("Tabelle e&infügen", self.tabelleRaster, symbol=self._sym("tabelle"))
        m.eintrag("Tabelle zeichnen(&W)", self.tabelleZeichnen, symbol=self._sym("tabelleZeichnen"))
        zu_tab = m.eintrag("Text in Tabelle umwandeln...", self.textInTabelle, symbol=self._sym("tabelleWahl"))
        zu_text = m.eintrag("Tabelle in Text konvertieren...", self.tabelleInText, symbol=self._sym("schnelltab"))

        def zustand():
            """Menüeinträge freigeben."""
            ed = self.ed
            zu_tab.setEnabled(bool(ed and ed.hat_auswahl() and ed.tabelle_an_marke() is None))
            zu_text.setEnabled(bool(ed and ed.tabelle_an_marke() is not None))
        m.aboutToShow.connect(zustand)
        return m

    def textInTabelle(self, k=None):
        """Bedienaktion »text In Tabelle«."""
        if not self.ed:
            return
        texte = _bearbeiten.auswahl_text(self.ed.kennung).split("\n") if not _bearbeiten.auswahl(self.ed.kennung).leer else []
        if not texte:
            self.w.statusBar().showMessage("Bitte zuerst den Text markieren, der eine Tabelle werden soll.", 5000)
            return
        d = TrennerDialog(self.w, zu_tabelle=True, texte=texte)
        if d.exec():
            self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_text_zu_tabelle(self.ed.kennung, d.trenner(), d.spalten()))

    def tabelleInText(self, k=None):
        """Bedienaktion »tabelle In Text«."""
        if not self.ed:
            return
        t = self.ed.tabelle_an_marke()
        if t is None:
            self.w.statusBar().showMessage("Die Schreibmarke steht in keiner Tabelle.", 5000)
            return
        d = TrennerDialog(self.w, zu_tabelle=False)
        if d.exec():
            self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_zu_text(self.ed.kennung, t.id, d.trenner(), d.geschachtelt.isChecked()))
