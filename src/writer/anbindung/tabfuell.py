"""Anbindung der Oberfläche an ``core.formatierung.absatz.tabfuell`` über ``framework.anbindung.tabfuell``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import fuell as _fw_fuell
from writer.werte import eigene_kopie


@cache
def fuell():
    return eigene_kopie(_fw_fuell())
