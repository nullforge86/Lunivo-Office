"""Allgemeine Datenhilfen ohne Fachbezug.

Tür des Pakets ``system.daten``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .unveraenderlich import Daten, auftauen, einfrieren

__all__ = ["Daten", "auftauen", "einfrieren"]
