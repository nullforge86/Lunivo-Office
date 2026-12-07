"""Anbindung der Oberfläche an ``core.dokument.modell.zusatz`` über ``framework.anbindung.zusatz``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import ki_autor as _fw_ki_autor, kommentar_farbe as _fw_kommentar_farbe, roemisch as _fw_roemisch
from writer.werte import eigene_kopie


@cache
def ki_autor():
    """Liefert ki autor als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_ki_autor())


def kommentar_farbe(geloest: bool = False) -> str:
    """Liefert kommentar farbe als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_kommentar_farbe(geloest))


def roemisch(n: int) -> str:
    """Liefert roemisch als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_roemisch(n))
