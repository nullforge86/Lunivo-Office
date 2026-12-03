"""Tür des Pakets ``writer.werkzeugleisten.register``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .register_daten import STILE_KATALOG, lade_register

__all__ = ["STILE_KATALOG", "lade_register"]
