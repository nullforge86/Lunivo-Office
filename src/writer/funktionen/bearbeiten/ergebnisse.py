"""Abgeleitete Dokumente (Vergleich, Zusammenführung) und die Wortstatistik: ordnet die Bedienung den Framework-Befehlen zu.
Die Oberfläche bekommt Nummern und Werte, nie ein Dokument."""
from __future__ import annotations

from framework.befehle import bearbeiten as _befehle
from writer.werte import eigene_kopie


def fassung_laden(pfad: str) -> int:
    """Eine Datei als Fassung zum Vergleichen oder Zusammenführen laden; → ihre Nummer."""
    return _befehle.fassung_laden(pfad)


def ergebnis_verwerfen(nummer: int) -> None:
    """Gemerktes Ergebnis freigeben."""
    _befehle.ergebnis_verwerfen(nummer)


def ergebnis_einsetzen(kennung: int, nummer: int) -> bool:
    """Das bereitgehaltene Dokument ``nummer`` als Inhalt des Dokuments ``kennung`` einsetzen."""
    return _befehle.ergebnis_einsetzen(kennung, nummer)


def dokumente_vergleichen(kennung: int, fassung: int, autor: str) -> tuple[int, dict]:
    """→ (Nummer des Ergebnisses mit nachverfolgten Änderungen, Statistik)."""
    nummer, st = _befehle.vergleichen(kennung, fassung, autor)
    return nummer, eigene_kopie(st)


def dokumente_zusammenfuehren(kennung: int, fassungen: list[tuple[str, int]]) -> tuple[int, dict, list[str]]:
    """→ (Nummer des Ergebnisses, Statistik, Konflikte)."""
    nummer, st, konflikte = _befehle.zusammenfuehren(kennung, tuple(fassungen))
    return nummer, eigene_kopie(st), list(konflikte)


def texte_des_dokuments(kennung: int) -> list[str]:
    """Die Texte der Absätze des Dokuments für die Wortstatistik."""
    return list(_befehle.texte_des_dokuments(kennung))
