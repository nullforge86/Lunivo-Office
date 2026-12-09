"""Unveränderliche Übergabewerte des Dashboards."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Reiter:
    """Ein Filter des Dashboards: Dokumentart, Textstichwort und zugehörige Dateiendungen."""

    art: str
    text: str
    endungen: tuple[str, ...]


@dataclass(frozen=True)
class Neuknopf:
    """Eine Anwendung mit „Neu …“; ``bereit`` ist falsch, solange es den Editor nicht gibt."""

    art: str
    text: str
    bereit: bool


@dataclass(frozen=True)
class Eintrag:
    """Ein Eintrag der Navigation; ``bereich`` ist wahr, wenn er den Inhalt der Startseite wechselt."""

    schluessel: str
    text: str
    bereich: bool = False


@dataclass(frozen=True)
class Dokumenteintrag:
    """Eine Zeile der Dokumentliste; ``geaendert`` und ``bytes`` sind ``None``, wenn die Datei fehlt."""

    pfad: str
    name: str
    ordner: str
    art: str
    geaendert: float | None
    bytes: int | None
    favorit: bool = False

    @property
    def vorhanden(self) -> bool:
        """Wahr, wenn die Datei gelesen werden kann."""
        return self.geaendert is not None


@dataclass(frozen=True)
class Angaben:
    """Zusätzliche Angaben der Dokumentdetails; ``bild`` sind die RGBA-Bytes der ersten Seite (leer ohne Vorschau)."""

    seiten: int | None
    erstellt: str
    breite: int
    hoehe: int
    bild: bytes
