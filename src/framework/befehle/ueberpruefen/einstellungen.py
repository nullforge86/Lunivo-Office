"""Einstellungen der Funktion „Überprüfen“: Darstellung des Markups in Sprechblasen."""
from __future__ import annotations

from core.objekte import formen as sprechblasen
from framework.schnittstellen.programm import Einstellungen

BALLONS = "sprechblasen/verwenden"
BALLON_WERTE = (("Sprechblasen für Überarbeitungen verwenden", "Immer"), ("Alle Überarbeitungen inline anzeigen", "Nie"),
                ("Nur Kommentare in Sprechblasen anzeigen", "Nur für Kommentare"))


def ballons(e: Einstellungen) -> str:
    """Einstellung, wann Sprechblasen verwendet werden."""
    return e.get(BALLONS, sprechblasen.STANDARD["verwenden"])


def ballons_setzen(e: Einstellungen, wert: str) -> None:
    """Einstellung der Sprechblasen speichern."""
    e.set(BALLONS, wert)
