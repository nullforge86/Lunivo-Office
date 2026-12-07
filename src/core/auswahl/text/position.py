"""Gemeinsame Positionsangaben innerhalb eines Dokuments."""

from __future__ import annotations

from dataclasses import dataclass

Pfad = tuple[int, ...]


@dataclass(frozen=True, order=True)
class Caret:
    """Schreibmarke: Pfad zum Absatz und Zeichenversatz."""
    pfad: Pfad
    versatz: int = 0
