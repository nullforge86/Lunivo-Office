"""Tür des Pakets ``writer.werkzeugleisten.kopffuss.band``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anschluss import KopfFussAnschluss
from .kontext_reiter import KOPFFUSS

__all__ = ["KOPFFUSS", "KopfFussAnschluss"]
