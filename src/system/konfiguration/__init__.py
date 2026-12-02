"""Speicher der Einstellungen (eine JSON-Datei, kein Fachwissen).

Tür des Pakets ``system.konfiguration``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .speicher import JsonSpeicher, gemeinsamer_speicher

__all__ = ["JsonSpeicher", "gemeinsamer_speicher"]
