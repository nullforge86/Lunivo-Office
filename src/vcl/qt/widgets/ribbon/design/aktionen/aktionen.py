"""Aktionen des Reiters „Entwurf“: Design, Farbschema, Schriftpaar und Effekt setzen. Die Werte stehen im Vorlagenkatalog (``writer.vorlagenkatalog``)."""
from __future__ import annotations

from writer import vorlagenkatalog as D


class DesignAktionen:
    def designSetzen(self, k=None, name="Lunivo"):
        """Design: Schrift der Überschriften und des Textes, Farbe der Überschriften — für das ganze Dokument (ein Schritt)."""
        if self.ed and name in D.designs():
            d = D.design(name)
            self.ed.design_anwenden(d["text"], d["kopf"], d["farbe"])

    def farbschemaSetzen(self, k=None, name="Lunivo"):
        if self.ed and name in D.farbschemen():
            self.ed.design_anwenden(None, None, D.ueberschrift_farbe(name))

    def _farbe_eigen(self):
        from vcl.qt.widgets.menues.dropdown.auswahl.farben import weitere_farben
        if self.ed and (c := weitere_farben(self.w, titel="Farbe der Überschriften")) is not None:
            self.ed.design_anwenden(None, None, c.name())

    def schriftpaarSetzen(self, k=None, name="Lunivo"):
        if self.ed and name in D.schriftpaare():
            kopf, text = D.schriftpaare()[name]
            self.ed.design_anwenden(text, kopf, None)

    def effektSetzen(self, k=None, name="Schlicht"):
        """Effekt an die markierte Form bzw. das markierte freie Bild; ist nichts markiert, an alle im Dokument."""
        from vcl.qt.rendering import formen as BL
        if not self.ed or name not in D.effekte():
            return
        z = BL.bildlayout_ziel(self.ed)
        if z is not None and z[0] == "frei":
            BL.format_setzen(self.ed, z, fx=dict(D.effekte()[name]))
        elif not BL.fx_alle(self.ed, D.effekte()[name]):
            self.w.statusBar().showMessage("Effekte gelten für Formen und frei liegende Bilder — im Dokument gibt es keine.", 5000)

    def designs(self, k=None): self._popup(self.menue_designsKlappe())

    def farbschema(self, k=None): self._popup(self.menue_farbenKlappe())

    def designSchriften(self, k=None): self._popup(self.menue_schriftartenKlappe())

    def designEffekte(self, k=None): self._popup(self.menue_effekteKlappe())
