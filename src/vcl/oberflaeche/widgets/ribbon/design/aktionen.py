"""Aktionen des Reiters „Entwurf“: Design, Farbschema, Schriftpaar und Effekt setzen. Die Werte stehen im Vorlagenkatalog (``writer.formatierungswerkzeuge.formatvorlagen.katalog``)."""
from __future__ import annotations

from writer.formatierungswerkzeuge.formatvorlagen import design, designs as D_designs, farbschemen, ueberschrift_farbe, schriftpaare, effekte
from vcl.oberflaeche.widgets.menues.auswahl import weitere_farben
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL


class DesignAktionen:
    """Bedienaktionen des Reiters „Entwurf“."""
    def designSetzen(self, k=None, name="Lunivo"):
        """Design: Schrift der Überschriften und des Textes, Farbe der Überschriften — für das ganze Dokument (ein Schritt)."""
        if self.ed and name in D_designs():
            d = design(name)
            self.ed.design_anwenden(d["text"], d["kopf"], d["farbe"])

    def farbschemaSetzen(self, k=None, name="Lunivo"):
        """Bedienaktion »farbschema Setzen«."""
        if self.ed and name in farbschemen():
            self.ed.design_anwenden(None, None, ueberschrift_farbe(name))

    def _farbe_eigen(self):
        """Eigene Überschriftenfarbe wählen."""
        if self.ed and (c := weitere_farben(self.w, titel="Farbe der Überschriften")) is not None:
            self.ed.design_anwenden(None, None, c.name())

    def schriftpaarSetzen(self, k=None, name="Lunivo"):
        """Bedienaktion »schriftpaar Setzen«."""
        if self.ed and name in schriftpaare():
            kopf, text = schriftpaare()[name]
            self.ed.design_anwenden(text, kopf, None)

    def effektSetzen(self, k=None, name="Schlicht"):
        """Effekt an die markierte Form bzw. das markierte freie Bild; ist nichts markiert, an alle im Dokument."""
        if not self.ed or name not in effekte():
            return
        z = BL.bildlayout_ziel(self.ed)
        if z is not None and z[0] == "frei":
            BL.format_setzen(self.ed, z, fx=dict(effekte()[name]))
        elif not BL.fx_alle(self.ed, effekte()[name]):
            self.w.statusBar().showMessage("Effekte gelten für Formen und frei liegende Bilder — im Dokument gibt es keine.", 5000)

    def designs(self, k=None):
        """Bedienaktion »designs«."""
        self._popup(self.menue_designsKlappe())

    def farbschema(self, k=None):
        """Bedienaktion »farbschema«."""
        self._popup(self.menue_farbenKlappe())

    def designSchriften(self, k=None):
        """Bedienaktion »design Schriften«."""
        self._popup(self.menue_schriftartenKlappe())

    def designEffekte(self, k=None):
        """Bedienaktion »design Effekte«."""
        self._popup(self.menue_effekteKlappe())
