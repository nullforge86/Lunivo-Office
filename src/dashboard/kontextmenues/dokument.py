"""Kontextmenü eines Dokuments als Beschreibung aus ``daten/dashboard.json``."""
from __future__ import annotations

from dashboard.anbindung import daten


def dokumentmenue_zeilen() -> list[dict]:
    """Die Zeilen für den Menü-Baustein."""
    return daten()["dokumentmenue"]
