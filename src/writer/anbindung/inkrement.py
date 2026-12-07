"""Anbindung der Oberfläche an ``core.korrektur.funde.inkrement`` über ``framework.anbindung.inkrement``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations


from framework.anbindung import lohnt as _fw_lohnt, pruefbereich as _fw_pruefbereich, schmutz_abbilden as _fw_schmutz_abbilden
from writer.werte import eigene_kopie


def lohnt(laenge: int, von: int, bis: int) -> bool:
    """Wahr, wenn sich eine schrittweise Verarbeitung des Bereichs lohnt."""
    return eigene_kopie(_fw_lohnt(laenge, von, bis))


def pruefbereich(text: str, a: int, b: int, absaetze: int = 1) -> tuple[int, int]:
    """Den geänderten Bereich auf ganze Absätze samt Sicherheitsbereich erweitern."""
    return eigene_kopie(_fw_pruefbereich(text, a, b, absaetze))


def schmutz_abbilden(bereich: tuple[int, int] | None, pos: int, entfernt: int, hinzu: int) -> tuple[int, int]:
    """Den bisher ungeprüften Bereich in die neuen Positionen umrechnen und um die neue Änderung erweitern."""
    return eigene_kopie(_fw_schmutz_abbilden(bereich, pos, entfernt, hinzu))
