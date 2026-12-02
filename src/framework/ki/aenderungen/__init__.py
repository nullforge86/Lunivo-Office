"""Tür des Pakets ``framework.ki.aenderungen``: wortgenaue Änderungen zwischen KI-Ergebnis und Ausgangstext. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .ki_diff import STUECKE, aenderungen, ersetze_ergebnis

__all__ = ["STUECKE", "aenderungen", "ersetze_ergebnis"]
