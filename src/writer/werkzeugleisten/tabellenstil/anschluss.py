"""Anschluss des Reiters „Tabellenstil“ ans Framework: Abfragen für Auswahl und Vorschau, Befehle auf die Tabelle."""
from __future__ import annotations

from framework.befehle import tabellenstil as _fw


def stile():
    """Reicht ``stile`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.stile()


def themenfarben():
    """Reicht ``themenfarben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.themenfarben()


def stiloptionen():
    """Reicht ``stiloptionen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.stiloptionen()


def diagonalmuster():
    """Reicht ``diagonalmuster`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.diagonalmuster()


def stilangabe(schluessel: str, farbe: str) -> str:
    """Reicht ``stilangabe`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.stilangabe(schluessel, farbe)


def vorschau(vorlage: str, optionen: int, zeilen: int, spalten: int):
    """Reicht ``vorschau`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.vorschau(vorlage, optionen, zeilen, spalten)


def stand(kennung: int, tabellen_id: int):
    """Reicht ``stand`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.stand(kennung, tabellen_id)


def stil_anwenden(kennung: int, tabellen_id: int, vorlage: str, rahmenfarbe: str) -> bool:
    """Reicht ``stil_anwenden`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.stil_anwenden(kennung, tabellen_id, vorlage, rahmenfarbe)


def option_umschalten(kennung: int, tabellen_id: int, bit: int, themenfarbe: str, rahmenfarbe: str) -> bool:
    """Reicht ``option_umschalten`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.option_umschalten(kennung, tabellen_id, bit, themenfarbe, rahmenfarbe)


def themenfarbe_setzen(kennung: int, tabellen_id: int, farbe: str, rahmenfarbe: str) -> bool:
    """Reicht ``themenfarbe_setzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.themenfarbe_setzen(kennung, tabellen_id, farbe, rahmenfarbe)


def rahmen(kennung: int, tabellen_id: int, zellen, seiten, linie: str) -> bool:
    """Reicht ``rahmen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.rahmen(kennung, tabellen_id, tuple(zellen), tuple(seiten), linie)


def linie_malen(kennung: int, tabellen_id: int, zelle, kante: str, linie: str) -> bool:
    """Reicht ``linie_malen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.linie_malen(kennung, tabellen_id, tuple(zelle), kante, linie)


def diagonale(kennung: int, tabellen_id: int, zellen, muster: str, farbe: str, breite_pt: float, art: str, zusammenfuehren: bool) -> bool:
    """Reicht ``diagonale`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.diagonale(kennung, tabellen_id, tuple(zellen), muster, farbe, breite_pt, art, zusammenfuehren)


def format_loeschen(kennung: int, tabellen_id: int, rahmenfarbe: str) -> bool:
    """Reicht ``format_loeschen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.format_loeschen(kennung, tabellen_id, rahmenfarbe)
