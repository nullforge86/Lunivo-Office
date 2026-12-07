"""Aktionen der Lesehilfen in der Ansicht: Text ausblenden und Silben farbig anzeigen. Schalter und Befehle liegen im Farmwork."""
from __future__ import annotations

from framework.befehle import ansicht as lesehilfe


class LesenAktionen:
    """Bedienaktionen der Lesehilfen."""
    def ausblenden(self, k=None):
        """Markierten Text als „ausgeblendet“ formatieren (Strg+Umschalt+H)."""
        fw = self._ansicht()
        if fw is not None:
            fw.ausblenden_umschalten()

    def an_ausblenden(self):
        """Schaltzustand von »ausblenden«: Wahr, wenn eingeschaltet."""
        fw = self._ansicht()
        return bool(fw is not None and fw.ausgeblendet())

    def silbenfarben(self, k=None):
        """Bedienaktion »silbenfarben«."""
        an = lesehilfe.silben_umschalten(self.w.settings)
        self.w.silbenfarben_anwenden()
        self.w.statusBar().showMessage("Silben werden farbig angezeigt." if an else "Silbenfarben aus.", 4000)

    def an_silbenfarben(self):
        """Schaltzustand von »silbenfarben«: Wahr, wenn eingeschaltet."""
        return lesehilfe.silben_an(self.w.settings)
