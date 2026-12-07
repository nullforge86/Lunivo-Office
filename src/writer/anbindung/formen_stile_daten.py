"""Anbindung der Oberfläche an ``core.objekte.formen.formen_stile_daten`` über ``framework.anbindung.formen_stile_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import spalten as _fw_spalten, zeilen as _fw_zeilen
from writer.werte import eigene_kopie


@cache
def spalten():
    """Liefert spalten als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_spalten())


@cache
def zeilen():
    """Liefert zeilen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_zeilen())
