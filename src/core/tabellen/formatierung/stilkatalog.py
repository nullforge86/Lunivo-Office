"""Voreingestellte Tabellenstile: Linienbild je Stil, Themenfarben und die Formatoptionen (Schattierungsfüllung).

Hier stehen nur Werte. Wie daraus Zellformate werden, rechnet ``stilberechnung.py``."""
from __future__ import annotations

from dataclasses import dataclass

from core.formatierung.farben import Farbe

DUENN, DICK = 0.5, 1.5                                          # Linienstärken der Stile in pt
STIFTBREITEN: tuple[float, ...] = (0.25, DUENN, 0.75, 1.0, DICK, 2.25, 3.0, 4.5, 6.0)   # wählbare Stärken des Rahmenstifts in pt

# Formatoptionen als Bits im Tabellenformat ``optionen``
KOPF, STREIFEN, ERSTE_SPALTE, STREIFEN_SPALTEN, LETZTE_ZEILE, LETZTE_SPALTE = 1, 2, 4, 8, 16, 32

THEMENFARBEN: tuple[tuple[str, str], ...] = (
    ("Schwarz", Farbe.SCHWARZ), ("Blau", "#4874cb"), ("Orange", "#ee822f"), ("Gelb", "#f2ba02"),
    ("Grün", "#75bd42"), ("Türkis", "#30c0b4"), ("Rot", "#e54c5e"))


@dataclass(frozen=True)
class Tabellenstil:
    """Linienbild eines Stils: Stärken in pt (0 = keine Linie)."""

    schluessel: str
    oben: float = 0.0
    unten: float = 0.0
    links: float = 0.0
    rechts: float = 0.0
    innen_h: float = 0.0
    innen_v: float = 0.0
    kopflinie: float = 0.0                                      # Linie unter der ersten Zeile
    spaltenlinie: float = 0.0                                   # Linie rechts der ersten Spalte
    aussen_art: str = "einfach"
    diagonale: bool = False                                     # Diagonale in der ersten Zelle
    flaeche: bool = False                                       # gefüllter Stil mit weißen Innenlinien


def _gitter(schluessel: str, aussen: float = DUENN, art: str = "einfach", diagonale: bool = False) -> Tabellenstil:
    """Tabellenstil mit Gitterlinien in gleicher Breite."""
    return Tabellenstil(schluessel, aussen, aussen, aussen, aussen, DUENN, DUENN, aussen_art=art, diagonale=diagonale)


STILE: tuple[Tabellenstil, ...] = (
    Tabellenstil("Stil 1"),
    Tabellenstil("Stil 2", oben=DICK, unten=DICK, kopflinie=DUENN),
    Tabellenstil("Stil 3", oben=DUENN, unten=DUENN),
    Tabellenstil("Stil 4", oben=DUENN, unten=DUENN, innen_h=DUENN),
    Tabellenstil("Stil 5", kopflinie=DUENN, spaltenlinie=DUENN),
    _gitter("Stil 6", diagonale=True),
    Tabellenstil("Stil 7", DUENN, DUENN, DUENN, DUENN, innen_h=DUENN),
    _gitter("Stil 8"),
    _gitter("Stil 9", DICK),
    _gitter("Stil 10", DICK, "doppelt"),
    Tabellenstil("Stil 11", oben=DUENN, unten=DUENN, innen_h=DUENN, innen_v=DUENN),
    Tabellenstil("Stil 12", innen_h=DUENN, innen_v=DUENN, flaeche=True),
)

STANDARD_STIL = "Stil 8"                                        # gilt, wenn eine Option ohne gewählten Stil eingeschaltet wird
