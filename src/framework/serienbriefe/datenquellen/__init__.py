"""Tür des Pakets ``framework.serienbriefe.datenquellen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .serienquelle import quelle_lesen, tabelle_lesen, zugeordnet

__all__ = ["quelle_lesen", "tabelle_lesen", "zugeordnet"]
