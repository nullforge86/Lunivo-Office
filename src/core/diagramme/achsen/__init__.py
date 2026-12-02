"""Tür des Pakets ``core.diagramme.achsen``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .skala import achsenskala, printf_format, zahl_text

__all__ = ["achsenskala", "printf_format", "zahl_text"]
