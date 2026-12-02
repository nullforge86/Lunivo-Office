"""Tür des Pakets ``framework.ereignisse``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .ereignissteuerung import Melder, melder

__all__ = ["Melder", "melder"]
