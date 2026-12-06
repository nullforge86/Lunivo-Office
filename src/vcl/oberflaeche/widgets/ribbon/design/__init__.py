"""Aktionen und Klappen des Reiters „Entwurf“ (Designs).

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier.
"""
from __future__ import annotations

from .aktionen import DesignAktionen
from .klappen import DesignKlappen
from .band_befehle import DesignBandBefehle

__all__ = ["DesignAktionen", "DesignKlappen", "DesignBandBefehle"]
