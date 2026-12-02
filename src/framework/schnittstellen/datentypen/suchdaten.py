"""Ergebnisse der Suchen für den KI-Chat als unveränderliche Übergabetypen: Fundstellen der Dokumentensuche, Treffer der Websuche, Indexbericht."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Fundstelle:
    """Ein Abschnitt aus einem freigegebenen Dokument."""
    datei: str
    pfad: str
    ort: str
    titel: str
    text: str


@dataclass(frozen=True)
class Webtreffer:
    """Ein Treffer der Websuche."""
    titel: str
    url: str
    text: str


@dataclass(frozen=True)
class IndexBericht:
    """Was eine Aktualisierung des Dokumentindex getan hat (Zahl der Dateien je Art; ``offen``: wegen Zeitgrenze oder Abbruch noch nicht gelesen)."""
    neu: int = 0
    geaendert: int = 0
    entfernt: int = 0
    fehler: int = 0
    offen: int = 0
