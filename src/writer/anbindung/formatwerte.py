"""Anbindung der Oberfläche an ``core.layout.drucklayout.grundlagen.formatwerte`` über ``framework.anbindung.formatwerte``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache
from typing import NamedTuple

from framework.anbindung import (standard_familie as _fw_standard_familie, abstaende as _fw_abstaende, einzuege as _fw_einzuege, richtung as _fw_richtung,
    tabfuellung as _fw_tabfuellung, zeilenabstand as _fw_zeilenabstand, tabstopps as _fw_tabstopps, schrift as _fw_schrift)
from writer.werte import eigene_kopie


@cache
def standard_familie():
    """Liefert standard familie als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_standard_familie())


def abstaende(a: Mapping) -> tuple[float, float]:
    """Liefert abstaende als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_abstaende(a))


def einzuege(a: Mapping) -> tuple[float, float, float]:
    """(links, rechts, erste Zeile zusätzlich)."""
    return eigene_kopie(_fw_einzuege(a))


def richtung(a: Mapping) -> str | None:
    """„rtl“ oder „ltr“, wenn der Absatz die Schreibrichtung festlegt; sonst ``None`` (das erste starke Zeichen entscheidet)."""
    return eigene_kopie(_fw_richtung(a))


def tabfuellung(a: Mapping) -> Mapping[float, str]:
    """Position (Bildpunkte) → Füllzeichen der Tabstopps („Position:Schlüssel;…“)."""
    return eigene_kopie(_fw_tabfuellung(a))


def zeilenabstand(a: Mapping) -> tuple[str, float]:
    """Liefert zeilenabstand als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_zeilenabstand(a))


class Schriftangabe(NamedTuple):
    """Eine Schrift: Familie, Größe in Punkt, Gewicht (400 normal, 700 fett) und Kursiv."""
    family: str
    size_pt: float
    weight: int = 400
    italic: bool = False


def schrift(z: Mapping) -> Schriftangabe:
    """Die Schrift eines Textstücks aus dem wirksamen Zeichenformat."""
    return Schriftangabe(*_fw_schrift(z))


def tabstopps(a: Mapping) -> tuple[tuple[float, int, str], ...]:
    """((Position, Art, Trennzeichen), …) der Tabstopps des Absatzformats, aufsteigend."""
    return eigene_kopie(_fw_tabstopps(a))
