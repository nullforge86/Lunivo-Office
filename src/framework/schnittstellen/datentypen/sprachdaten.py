"""Sprachpakete der lokalen Übersetzung (Argos) als unveränderliche Übergabetypen."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Sprachrichtung:
    """Eine Übersetzungsrichtung: Sprachcodes ``von``/``nach``, Anzeigename, bei ladbaren Paketen die Größe in MB (None = unbekannt)."""
    von: str
    nach: str
    name: str
    groesse_mb: int | None = None


@dataclass(frozen=True)
class Sprachpakete:
    """Antwort auf eine Abfrage oder Installation. ``fehler`` ist ``None``, wenn es geklappt hat. ``richtungen``: die noch ladbaren Richtungen
    (Abfrage); ``name``: das eben installierte Paket (Installation)."""
    richtungen: tuple[Sprachrichtung, ...] = ()
    fehler: str | None = None
    name: str = ""
