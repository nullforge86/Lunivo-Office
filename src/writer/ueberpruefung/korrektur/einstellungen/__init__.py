"""Tür des Pakets ``writer.ueberpruefung.korrektur.einstellungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .sprache import pruefsprache, pruefsprache_setzen

__all__ = ["pruefsprache", "pruefsprache_setzen"]
