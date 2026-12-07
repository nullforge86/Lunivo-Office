"""Aktionen der Hilfe-Knöpfe in der Ansicht: Handbuch, Tastenkürzel, Erweiterungen, Lesehilfe, Silbeneinstellungen. Nur Fenster öffnen."""
from __future__ import annotations
import vcl.oberflaeche.widgets.dialoge.lesen_hilfe as hilfe_dialoge
from vcl.oberflaeche.widgets.dialoge.lesen_hilfe import LesehilfeDialog, SilbenDialog


class HilfeAktionen:
    """Bedienaktionen des Reiters „Ansicht“."""
    def handbuch(self, k=None):
        """Bedienaktion »handbuch«."""
        hilfe_dialoge.handbuch(self.w).exec()

    def tastenHilfe(self, k=None):
        """Bedienaktion »tasten Hilfe«."""
        hilfe_dialoge.tastenkuerzel(self.w).exec()

    def erweiterungen(self, k=None):
        """Bedienaktion »erweiterungen«."""
        hilfe_dialoge.erweiterungen(self.w).exec()

    def lesehilfe(self, k=None):
        """Bedienaktion »lesehilfe«."""
        d = LesehilfeDialog(self.w)
        self._lh = d
        d.zeige(k if hasattr(k, "mapToGlobal") else None)

    def silbenEinstellen(self, k=None):
        """Bedienaktion »silben Einstellen«."""
        SilbenDialog(self.w).exec()
