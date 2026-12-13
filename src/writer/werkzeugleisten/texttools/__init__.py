"""Teile des Kontext-Reiters „Texttools“: Zustände und feste Werte.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .werte import STRICHE, WA_STILKACHELN
from .zustaende import TextToolsZustaende

__all__ = ["STRICHE", "TextToolsZustaende", "WA_STILKACHELN"]
