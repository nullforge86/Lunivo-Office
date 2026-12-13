"""Unveränderliche Vorgaben neuer freier Objekte (Textfeld, WordArt, Unterschrift) für die Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from framework.schnittstellen.datentypen.festwerte import Daten


@dataclass(frozen=True)
class DeckblattTextfeld:
    """Ein Platzhalter eines Deckblatts als freies Textfeld: die Angaben des Textfelds, seine Lage auf dem Blatt (Bildpunkte ab der linken
    oberen Blattecke) und seine Größe."""
    daten: Mapping[str, Daten]
    x: float
    y: float
    breite: float
    hoehe: float


@dataclass(frozen=True)
class TextfeldVorgabe:
    """Womit ein neues Textfeld beginnt: Text, Schrift, Schriftgröße in Punkt und Schriftfarbe."""
    text: str
    schrift: str
    pt: int
    farbe: str


@dataclass(frozen=True)
class WordartVorgabe:
    """Womit ein neues WordArt beginnt: Text, Nummer der Formatvorlage, Schriftgröße in Punkt und Schrift."""
    text: str
    vorlage: int
    pt: int
    schrift: str


@dataclass(frozen=True)
class Unterschriftform:
    """Eine Unterschrift als freie Form, wie der Kern sie aus Strichen oder einem getippten Namen gemacht hat: Größe im Dokument (Bildpunkte bei 96 dpi)
    und die Daten der Form (schreibgeschützt; ``unterschrift`` nennt die Art, ``zeichnung`` oder ``schriftzug``)."""
    breite: float
    hoehe: float
    daten: Mapping[str, Daten]
