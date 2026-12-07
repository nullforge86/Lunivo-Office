"""Anbindung der Oberfläche an ``core.objekte.wordart.textfx_daten`` über ``framework.anbindung.textfx_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import tiefe_faktor as _fw_tiefe_faktor, warp_formen as _fw_warp_formen, bahnen as _fw_bahnen
from writer.werte import eigene_kopie


@cache
def warp_formen():
    """Liefert warp formen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_warp_formen())


@cache
def bahnen():
    """Bahnen der Mehrfachlinien: (Abstand von der Mitte, Dicke) in Linienbreiten."""
    return eigene_kopie(_fw_bahnen())


def tiefe_faktor(mat: str, licht: str, t: float) -> float:
    """Helligkeitsfaktor einer Tiefenschicht ``t`` (0..1) nach Material und Beleuchtung."""
    return _fw_tiefe_faktor(mat, licht, t)
