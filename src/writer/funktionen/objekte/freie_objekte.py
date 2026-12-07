"""Freie Objekte (Textfeld, WordArt, Form, Bild): die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import TextfeldVorgabe, WordartVorgabe


def textfeld_standard() -> TextfeldVorgabe:
    """Standardwerte eines Textfelds."""
    return befehle.TEXTFELD_STANDARD


def wordart_standard() -> WordartVorgabe:
    """Standardwerte von WordArt."""
    return befehle.WORDART_STANDARD

def ist_verknuepft(kennung: int, schluessel: tuple[str, int]) -> bool:
    """Reicht ``ist_verknuepft`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.ist_verknuepft(kennung, schluessel)


def textfeld_hat_nachfolger(kennung: int, schluessel: tuple[str, int]) -> bool:
    """Wahr, wenn das Textfeld ein verknüpftes Folgefeld hat."""
    return befehle.hat_nachfolger(kennung, schluessel)


def ohne_hilfsangaben(schluessel: tuple[str, ...]) -> tuple[str, ...]:
    """Reicht ``ohne_hilfsangaben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.ohne_hilfsangaben(schluessel)
