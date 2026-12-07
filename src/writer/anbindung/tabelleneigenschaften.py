"""Anbindung der Oberfläche an ``core.tabellen.modell.tabelleneigenschaften`` über ``framework.anbindung.tabelleneigenschaften``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import vorgabe_aus_tabelleneigenschaften
from writer.werte import eigene_kopie


@cache
def vorgabe():
    """Liefert vorgabe als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorgabe_aus_tabelleneigenschaften())
