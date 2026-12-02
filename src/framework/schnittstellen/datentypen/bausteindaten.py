"""Textbausteine (AutoText) und Vorlesestimmen als unveränderliche Übergabetypen für die Oberfläche."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BausteinLauf:
    """Ein Textstück der Vorschau eines mitgelieferten Bausteins. Leere Farbe, Schrift und Größe 0 heißen: keine Angabe."""
    t: str = ""
    fett: bool = False
    kursiv: bool = False
    unter: bool = False
    durch: bool = False
    farbe: str = ""
    marker: str = ""
    pt: float = 0.0
    schrift: str = ""


@dataclass(frozen=True)
class BausteinAbsatz:
    """Ein Absatz der Vorschau; ``ausr``: „mitte“, „rechts“, „block“ oder leer (links)."""
    laeufe: tuple[BausteinLauf, ...] = ()
    ausr: str = ""


@dataclass(frozen=True)
class Baustein:
    """Ein Textbaustein. ``standard``: mitgeliefert (einfügbar, nicht änderbar). Name und ``standard`` zusammen bezeichnen ihn eindeutig;
    eingefügt wird er über diese beiden Werte. ``absaetze`` ist die formatierte Vorschau der mitgelieferten Bausteine."""
    name: str
    kuerzel: str = ""
    text: str = ""
    standard: bool = False
    absaetze: tuple[BausteinAbsatz, ...] = ()


@dataclass(frozen=True)
class Stimme:
    """Eine wählbare Vorlesestimme: ``kennung`` für die Einstellung, ``name`` für die Anzeige."""
    kennung: str
    name: str
