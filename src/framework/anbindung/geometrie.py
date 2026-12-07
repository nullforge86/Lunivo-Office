"""Anbindung an ``core.layout.drucklayout.grundlagen.geometrie``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from functools import cache

import core.layout.drucklayout.grundlagen as _k
from framework.schnittstellen.datentypen import fest


@cache
def blatt_abstand_px() -> float:
    """Abstand zwischen Blättern in Pixel."""
    return fest(_k.BLATT_ABSTAND_PX)
