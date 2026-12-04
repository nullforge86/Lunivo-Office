"""Zustände der Knöpfe für den Seitenhintergrund (Qt-frei): gedrückt (``an_…``)."""
from __future__ import annotations


class SeitenhintergrundZustaende:
    def an_netzlinien(self): return bool(self.ed and self.ed.gitter)
