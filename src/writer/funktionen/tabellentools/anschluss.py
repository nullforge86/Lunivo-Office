"""Anschluss des Reiters „Tabellentools“ ans Framework: Abfragen für die Fenster, Befehle auf die Tabelle."""
from __future__ import annotations

from framework.befehle import tabellenwerkzeuge as _fw


def eigenschaften(kennung: int, tabellen_id: int, zeile: int, spalte: int):
    """Reicht ``eigenschaften`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.eigenschaften(kennung, tabellen_id, zeile, spalte)


def kopfzeilen(kennung: int, tabellen_id: int) -> int:
    """Reicht ``kopfzeilen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.kopfzeilen(kennung, tabellen_id)


def hat_verbundene_zellen(kennung: int, tabellen_id: int) -> bool:
    """Reicht ``hat_verbundene_zellen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.hat_verbundene_zellen(kennung, tabellen_id)


def spalten_teilbar(kennung: int, tabellen_id: int, ab_spalte: int) -> bool:
    """Reicht ``spalten_teilbar`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.spalten_teilbar(kennung, tabellen_id, ab_spalte)


def formelfunktionen() -> tuple[str, ...]:
    """Funktionen für Tabellenformeln."""
    return tuple(_fw.formelfunktionen())


def formelrichtungen() -> tuple[str, ...]:
    """Richtungen für Tabellenformeln."""
    return tuple(_fw.formelrichtungen())


def formelvorschlag(kennung: int, tabellen_id: int, zeile: int, spalte: int) -> str:
    """Reicht ``formelvorschlag`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.formelvorschlag(kennung, tabellen_id, zeile, spalte)


def eigenschaften_anwenden(kennung: int, tabellen_id: int, aenderung: dict, zellen) -> bool:
    """``aenderung``: ``tabelle``, ``zeilen``, ``spalten``, ``zelle`` (jeweils eine Zuordnung, fehlend = unverändert)."""
    return _fw.eigenschaften_anwenden(kennung, tabellen_id, aenderung.get("tabelle", {}), aenderung.get("zeilen", {}),
                                      aenderung.get("spalten", {}), aenderung.get("zelle", {}), tuple(zellen))


def spalten_teilen(kennung: int, tabellen_id: int, ab_spalte: int) -> bool:
    """Reicht ``spalten_teilen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.spalten_teilen(kennung, tabellen_id, ab_spalte)


def formel_einfuegen(kennung: int, tabellen_id: int, zeile: int, spalte: int, formel: str, stellen: int | None) -> bool:
    """Reicht ``formel_einfuegen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.formel_einfuegen(kennung, tabellen_id, zeile, spalte, formel, stellen)


def schnell_rechnen(kennung: int, tabellen_id: int, zellen, funktion: str) -> bool:
    """Reicht ``schnell_rechnen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.schnell_rechnen(kennung, tabellen_id, tuple(zellen), funktion)
