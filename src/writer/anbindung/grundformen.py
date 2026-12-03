"""Anbindung der Oberfläche an ``core.geometrie.grundformen`` über ``framework.anbindung.grundformen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import formen_aus_grundformen
from writer.werte import eigene_kopie


@cache
def formen():
    return eigene_kopie(formen_aus_grundformen())
