"""Anbindung der Oberfläche an ``core.text.zahlformat`` über ``framework.anbindung.zahlformat``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import typen_aus_zahlformat, zahl_text as _fw_zahl_text
from writer.werte import eigene_kopie


@cache
def typen():
    """Liefert typen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(typen_aus_zahlformat())


def zahl_text(n: int, typ: str) -> str:
    """Die Zahl im gewählten Typ; liegt sie außerhalb der Grenzen, ``ValueError``."""
    return eigene_kopie(_fw_zahl_text(n, typ))
