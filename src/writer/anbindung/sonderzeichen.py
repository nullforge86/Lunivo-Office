"""Anbindung der Oberfläche an ``core.text.sonderzeichen`` über ``framework.anbindung.sonderzeichen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import sonderzeichen_liste as _fw_liste, unicode_bloecke as _fw_bloecke
from writer.werte import eigene_kopie


@cache
def sonderzeichen_liste():
    """Sonderzeichen des Fensters „Symbol“: Kennung, eingefügtes Zeichen und Bild in der Liste."""
    return eigene_kopie(_fw_liste())


@cache
def unicode_bloecke():
    """Unicode-Blöcke des Feldes „Subset“ in Unicode-Reihenfolge: Kennung, erster und letzter Code."""
    return eigene_kopie(_fw_bloecke())
