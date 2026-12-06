"""Übergabedaten des Reiters „Tabellentools“: unveränderliche Beschreibungen für das Fenster „Tabelleneigenschaften“."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Tabelleneigenschaften:
    """Stand der Tabelle an einer Zelle; Maße in Bildpunkten, ``0`` = automatisch."""
    breite_art: str                                             # auto | prozent | fest
    breite: float
    ausrichtung: str                                            # links | mitte | rechts
    einzug_links: float
    umgebend: bool                                              # frei platziert, der Text läuft darum herum
    frei_x: float
    frei_y: float
    zellpolster: float
    zellabstand: float
    alt_titel: str
    alt_text: str
    kopfzeilen: int
    zeile: int
    spalte: int
    zeilenhoehen: tuple[float, ...]
    zeilen_exakt: tuple[int, ...]
    spaltenbreiten: tuple[float, ...]
    vertikal: str                                               # oben | mitte | unten
    zellraender: tuple[float, float, float, float] | None       # oben, unten, links, rechts; ``None``: wie die ganze Tabelle
