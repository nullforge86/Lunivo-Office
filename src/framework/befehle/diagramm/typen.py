"""Eigene, unveränderliche Datentypen der Funktion „Diagramm“ für die Oberfläche."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Typkachel:
    """Ein Untertyp in der Galerie eines Typ-Knopfes: ``aktion`` ist ein Name für ``DiagrammBefehle.ausfuehren``, ``untertyp`` nennt das Bild."""
    untertyp: str
    name: str
    aktion: str
    gewaehlt: bool = False


@dataclass(frozen=True)
class Typgruppe:
    """Ein Abschnitt der Galerie mit Überschrift (z. B. „2D-Säule“) und seinen Kacheln."""
    titel: str
    kacheln: tuple[Typkachel, ...]
