"""Zustände der Knöpfe für den Seitenhintergrund (Qt-frei): gedrückt (``an_…``)."""
from __future__ import annotations


class SeitenhintergrundZustaende:
    """Zustände der Bedienelemente des Seitenhintergrunds."""
    def an_netzlinien(self):
        """Schaltzustand von »netzlinien«: Wahr, wenn eingeschaltet."""
        return bool(self.ed and self.ed.gitter)
