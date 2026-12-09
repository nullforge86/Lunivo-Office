"""Leiste über der Dokumentliste: Sortierung und Ansicht, ihre Möglichkeiten und der gespeicherte Stand."""
from __future__ import annotations

from dashboard.anbindung import daten, reiterplan
from framework.schnittstellen.programm import Einstellungen

_SORTIERUNG = "dashboard/sortierung"
_ANSICHT = "dashboard/ansicht"


def filterzeilen() -> list[dict]:
    """Die Zeilen des Menüs „Dokumenttyp“, eine je Filter aus ``reiter``; die erste ist „Alle“."""
    return [{"art": "wahl", "wert": r.art, "text": r.text, "aktion": "filtern", "zustand": "dokumenttyp"} for r in reiterplan()]


def sortierzeilen() -> list[dict]:
    """Die Zeilen des Sortiermenüs; die erste ist die Vorgabe."""
    return daten()["sortierung"]


def ansichten() -> tuple[dict, ...]:
    """Liste und Kacheln; die erste ist die Vorgabe."""
    return tuple(daten()["ansichten"])


def sortierung(einstellungen: Einstellungen) -> str:
    """Gespeicherte Sortierung, sonst die Vorgabe."""
    werte = [z["wert"] for z in sortierzeilen()]
    wert = einstellungen.get(_SORTIERUNG, "")
    return wert if wert in werte else werte[0]


def sortierung_merken(einstellungen: Einstellungen, wert: str) -> None:
    """Sortierung speichern."""
    einstellungen.set(_SORTIERUNG, wert)


def ansicht(einstellungen: Einstellungen) -> str:
    """Gespeicherte Ansicht, sonst die Vorgabe."""
    werte = [a["schluessel"] for a in ansichten()]
    wert = einstellungen.get(_ANSICHT, "")
    return wert if wert in werte else werte[0]


def ansicht_merken(einstellungen: Einstellungen, wert: str) -> None:
    """Ansicht speichern."""
    einstellungen.set(_ANSICHT, wert)
