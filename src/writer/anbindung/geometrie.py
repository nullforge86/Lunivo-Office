"""Anbindung der Oberfläche an ``core.layout.drucklayout.grundlagen.geometrie`` über ``framework.anbindung.geometrie``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import blatt_abstand_px as _fw_blatt_abstand_px
from writer.werte import eigene_kopie


@cache
def blatt_abstand_px():
    """Liefert blatt abstand px als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_blatt_abstand_px())
