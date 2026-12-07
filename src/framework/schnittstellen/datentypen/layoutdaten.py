"""Seitenübersicht für die Anzeige: Lage und Größe der Seiten im Dokumentfenster, Seitenzahl."""
from __future__ import annotations

from dataclasses import dataclass

from framework.schnittstellen.datentypen.zeichenliste import Zeichenliste


@dataclass(frozen=True)
class Seitenansicht:
    """Lage und Größe einer Seite in der Ansicht."""
    nummer: int                                 # ab 1
    x: float
    y: float
    breite: float
    hoehe: float
    inhalt: Zeichenliste | None = None


@dataclass(frozen=True)
class Seitenuebersicht:
    """Alle Seiten der Ansicht."""
    seiten: tuple[Seitenansicht, ...] = ()

    @property
    def anzahl(self) -> int:
        """Anzahl der Seiten."""
        return len(self.seiten)
