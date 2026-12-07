"""Übergabedaten des Reiters „Tabellenstil“: unveränderliche Beschreibungen für Auswahl und Vorschau."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Farbwahl:
    """Wählbare Farbe: Name und Wert."""
    name: str
    wert: str


@dataclass(frozen=True)
class Stiloption:
    """Option eines Tabellenstils: Bit und Text."""
    bit: int
    text: str


@dataclass(frozen=True)
class Vorschaulinie:
    """Linie in der Stilvorschau, in Anteilen der Fläche."""
    x1: float                                       # Anteile der Vorschaufläche der Zelle
    y1: float
    x2: float
    y2: float
    farbe: str
    breite_pt: float
    art: str


@dataclass(frozen=True)
class Vorschauzelle:
    """Zelle in der Stilvorschau."""
    zeile: int
    spalte: int
    hintergrund: str                                # leer: ohne Füllung
    schriftfarbe: str                               # leer: gewöhnliche Schriftfarbe
    linien: tuple[Vorschaulinie, ...]


@dataclass(frozen=True)
class Stilstand:
    """Stand des Tabellenstils: gestaltet, Vorlage, Optionen, Farbe."""
    gesetzt: bool                                   # ob die Tabelle schon gestaltet wurde
    vorlage: str
    schluessel: str
    farbe: str
    optionen: int


@dataclass(frozen=True)
class Diagonalmuster:
    """Diagonalmuster mit seinen Linien."""
    schluessel: str
    linien: tuple[tuple[tuple[float, float], tuple[float, float]], ...]
