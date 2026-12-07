"""Lesehilfe: farbige Silben. Liest und ändert den Schalter in den Einstellungen; die Farben selbst berechnet der Programmkern."""
from __future__ import annotations

from core.formatierung import schrift as silbenfarben_modell
from framework.schnittstellen.programm import Einstellungen

SILBEN_AN = "lesehilfe/silben/an"


def silben_an(e: Einstellungen) -> bool:
    """Wahr, wenn die Silbenfarben eingeschaltet sind."""
    return silbenfarben_modell.silben_an(e)


def silben_umschalten(e: Einstellungen) -> bool:
    """Schaltet die Silbenfarben um und gibt den neuen Zustand zurück."""
    neu = not silben_an(e)
    e.set(SILBEN_AN, neu)
    return neu
