"""Deckblätter: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import DeckblattTextfeld
from writer.werte import unveraenderlich


def deckblatt_namen() -> tuple[str, ...]:
    return unveraenderlich(befehle.NAMEN)

def deckblatt_entfernen(kennung: int) -> bool:
    return befehle.entfernen(kennung)


def deckblatt_kennzeichen(name: str | None = None) -> list[tuple[str, dict, dict]]:
    """Der Absatz, der ein Blatt als Deckblatt ``name`` kennzeichnet (ohne Namen: Deckblatt aus einem eigenen Bild): (Text, Absatzformat,
    Zeichenformat) als eigene Kopien."""
    from writer.werte import eigene_kopie
    felder = befehle.kennzeichen(name) if name else befehle.kennzeichen()
    return [(text, eigene_kopie(af), eigene_kopie(zf)) for text, af, zf in felder]


def deckblatt_textfelder(name: str, blatt_b: float, blatt_h: float, quer: bool) -> tuple[DeckblattTextfeld, ...]:
    """Die Platzhalter der Gestaltung ``name`` als frei platzierbare Textfelder für ein Blatt ``blatt_b`` × ``blatt_h`` (Bildpunkte)."""
    return befehle.textfelder(name, blatt_b, blatt_h, quer)


def deckblatt_gruppe(name: str) -> str:
    """Die Gruppe der Galerie, zu der die Gestaltung ``name`` gehört."""
    return befehle.gruppe(name)
