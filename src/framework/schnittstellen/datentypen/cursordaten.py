"""Schreibmarke für die Anzeige: Lage und Höhe in Seitenkoordinaten."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Schreibmarke:
    """Lage der Schreibmarke auf einer Seite."""
    seite: int
    x: float
    y: float
    hoehe: float
    sichtbar: bool = True
