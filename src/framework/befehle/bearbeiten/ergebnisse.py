"""Abgeleitete Dokumente (Vergleich, Zusammenführung): Das Framework erzeugt sie aus dem Dokument einer Kennung und hält sie unter
einer Nummer bereit, bis sie in ein neues Blatt eingesetzt werden. Dazu Abfragen, die das ganze Dokument lesen (Wortstatistik)."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from framework.schnittstellen.datentypen import Daten, fest
from framework.sitzungen import sitzung as _steuerung
from framework.dokumentverwaltung.dateizugriff import lade_modell
from core.bearbeitung.protokoll import BearbeitungsFehler
from core.aenderungsverfolgung.vergleich import vergleichen as kern_vergleichen, zusammenfuehren as kern_zusammenfuehren
from core.text import texte_des_dokuments as texte

_ERGEBNISSE: dict = {}                 # Nummer → Dokument (oder ``None``), bis es eingesetzt oder verworfen ist
_naechste = [1]


def _sitzung(kennung: int):
    """Bearbeitungssitzung zur Dokumentkennung."""
    return _steuerung._sitzungen[kennung].sitzung


def _merken(dokument) -> int:
    """Dokument als Ergebnis merken und seine Nummer vergeben."""
    nummer = _naechste[0]
    _naechste[0] += 1
    _ERGEBNISSE[nummer] = dokument
    return nummer


def fassung_laden(pfad: str) -> int:
    """Eine Datei als Fassung zum Vergleichen oder Zusammenführen laden; → ihre Nummer. Eine unlesbare Datei löst den Fehler des Ladens aus."""
    return _merken(lade_modell(pfad).document)


def ergebnis_verwerfen(nummer: int) -> None:
    """Gemerktes Ergebnis freigeben."""
    _ERGEBNISSE.pop(nummer, None)


def ergebnis_einsetzen(kennung: int, nummer: int) -> bool:
    """Das bereitgehaltene Dokument ``nummer`` als Inhalt des Dokuments ``kennung`` einsetzen; ``False``, wenn der Kern ablehnt."""
    ziel = _ERGEBNISSE.pop(nummer)
    try:
        _sitzung(kennung).dokument_ersetzen(ziel)
    except BearbeitungsFehler:
        return False
    return True


def vergleichen(kennung: int, fassung: int, autor: str) -> tuple[int, Mapping[str, Daten]]:
    """Das Dokument mit der geladenen Fassung vergleichen: → (Nummer des Ergebnisses mit nachverfolgten Änderungen, Statistik)."""
    ziel, st = kern_vergleichen(_sitzung(kennung).dokument, _ERGEBNISSE.pop(fassung), autor)
    return _merken(ziel), fest(st)


def zusammenfuehren(kennung: int, fassungen: Sequence[tuple[str, int]]) -> tuple[int, Mapping[str, Daten], tuple[str, ...]]:
    """Überarbeitete Fassungen ((Autor, Nummer der geladenen Fassung) …) mit dem Dokument zusammenführen: → (Nummer des Ergebnisses, Statistik, Konflikte)."""
    ziel, st, konflikte = kern_zusammenfuehren(_sitzung(kennung).dokument, [(autor, _ERGEBNISSE.pop(nr)) for autor, nr in fassungen])
    return _merken(ziel), fest(st), tuple(konflikte)


def texte_des_dokuments(kennung: int) -> tuple[str, ...]:
    """Die Texte der Absätze des Dokuments (samt denen in Tabellen) für die Wortstatistik."""
    return tuple(texte(_sitzung(kennung).dokument))
