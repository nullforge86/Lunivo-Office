"""Tür des Pakets ``system.dateisystem``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dateisystem import datenordner, fsync_oeffnen, ordner_oeffnen

__all__ = ["datenordner", "fsync_oeffnen", "ordner_oeffnen"]
