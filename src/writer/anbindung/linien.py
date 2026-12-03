"""Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.objekte.linien`` über ``framework.anbindung.linien``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import stile_aus_linien
from writer.werte import eigene_kopie


@cache
def stile():
    return eigene_kopie(stile_aus_linien())
