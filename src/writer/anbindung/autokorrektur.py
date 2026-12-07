"""Anbindung der Oberfläche an ``core.korrektur.rechtschreibung.autokorrektur`` über ``framework.anbindung.autokorrektur``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import schalter as _fw_schalter
from writer.werte import eigene_kopie


@cache
def schalter():
    """Liefert schalter als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_schalter())
