"""Einfügen ▸ Seitenzahl: Vorgaben-Galerie, Fenster „Seitenzahl einfügen“, Seitenzahlen entfernen."""
from __future__ import annotations

from writer.anbindung import seitenzahl as _seitenzahl
from writer.funktionen import bearbeiten as _bearbeiten


class EinfuegenSeitenzahlen:
    def menue_seitenzahlKlappe(self):
        """Seitenzahl wie in der Vorlage: zehn Vorgaben (Kopf-/Fußzeile links, Mitte, rechts, außen, innen), darunter Einfügen … und Entfernen.
        „außen“ und „innen“ wechseln die Seite zwischen geraden und ungeraden Seiten."""
        from PySide6.QtCore import QSize
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
        from vcl.qt.widgets.bausteine.symbole.medien import seitenzahl_zeichner
        m = RasterAuswahl(self.w, titel="Vorgaben", spalten=5, groesse=QSize(92, 96), beschriftet=True)
        for schl, text, ort, ausr in _seitenzahl.vorgaben():
            m.kachel(schl, text, seitenzahl_zeichner(ort, ausr)).setCheckable(False)
        m.gewaehlt.connect(lambda schl: self._seitenzahl_vorgabe(schl))
        m.fuss("Seitenzahl einfügen …", self.seitenzahlEinfuegen)
        m.fuss("Seitenzahlen entfernen", self.seitenzahlenEntfernen)
        return m

    def _seitenzahl_vorgabe(self, schl: str) -> None:
        _s, _t, ort, ausr = next(v for v in _seitenzahl.vorgaben() if v[0] == schl)
        if self.ed:
            self.ed.ansicht._befehl(lambda: _bearbeiten.seitenzahl_vorgabe_setzen(self.ed.kennung, ort, ausr))
            self.ed.pageApplied.emit()

    def seitenzahlEinfuegen(self, k=None):
        """Fenster „Seitenzahl einfügen“; „Übernehmen für“ entscheidet, welche Abschnitte es trifft. „Von aktueller Seite“ beginnt am
        Anfang der Seite mit der Schreibmarke einen neuen Abschnitt (wie in der Vorlage)."""
        if not self.ed:
            return
        from vcl.qt.widgets.dialoge.einfuegen import SeitenzahlDialog
        d = SeitenzahlDialog(self.w, self.ed.abschnitt_seite())
        if d.exec():
            self.ed.seitenzahl_anwenden(d.werte())

    def seitenzahlenEntfernen(self, k=None):
        if not self.ed:
            return
        entfernt = [None]

        def entfernen() -> bool:
            entfernt[0] = _bearbeiten.seitenzahlen_entfernen(self.ed.kennung)
            return bool(entfernt[0])
        self.ed.ansicht._befehl(entfernen)
        if entfernt[0] is not None or self.ed.nur_lesen():
            self.ed.pageApplied.emit()
        else:
            self.w.statusBar().showMessage("In Kopf- und Fußzeile steht keine Seitenzahl.", 4000)

    def seitenzahlKlappe(self, k=None):
        self.w.insert_page_number()
