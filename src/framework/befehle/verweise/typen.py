"""Eigene, unveränderliche Datentypen der Funktion „Verweise“ für die Oberfläche."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BeschriftungsStart:
    """Ausgangswerte des Fensters „Beschriftung“."""
    eigene: tuple[str, ...]          # eigene Bezeichnungen aus den Einstellungen
    objekt: bool                     # an der Schreibmarke steht eine Tabelle oder ein Objekt
    label: str                       # vorgeschlagene Bezeichnung („Tabelle“ oder „Abbildung“)


@dataclass(frozen=True)
class Beschriftung:
    """Ein Beschriftungsabsatz: ``pos`` ist die Stelle im Rohtext, ``block`` die Kennung des Absatzes."""
    label: str
    text: str
    pos: int
    block: int


@dataclass(frozen=True)
class Textmarke:
    """Eine Textmarke mit ihrem Bereich im Rohtext."""
    name: str
    von: int
    bis: int


@dataclass(frozen=True)
class QuerverweisZiel:
    """Ein mögliches Ziel eines Querverweises oder internen Hyperlinks. ``art``: „Überschrift“, „Nummeriertes Element“, „Textmarke“,
    „Fußnote“, „Endnote“ oder die Bezeichnung einer Beschriftung; ``text`` ist die Anzeige. Felder, die ein Ziel nicht hat, sind ``None``."""
    art: str
    text: str
    pos: int | None = None
    block: int | None = None
    von: int | None = None
    bis: int | None = None
    nummer: str | None = None
    inhalt: str | None = None
    name: str | None = None


@dataclass(frozen=True)
class Quelle:
    """Eine Literaturquelle des Dokuments; ``tag`` ist ihr Kürzel."""
    tag: str
    typ: str = ""
    autor: str = ""
    titel: str = ""
    jahr: str = ""
    verlag: str = ""
    ort: str = ""
    url: str = ""


@dataclass(frozen=True)
class IndexStart:
    """Ausgangswerte des Fensters „Indexeintrag festlegen“."""
    vorschlag: str
    marken: tuple[str, ...]
    auswahl: bool


@dataclass(frozen=True)
class VerzeichnisZeile:
    """Eine Zeile eines Verzeichnisses (Inhalts- oder Stichwortverzeichnis), wie der Kern sie setzt: ``text`` links (eingezogen nach ``ebene``), ``seite`` rechtsbündig
    (leer, wenn die Seitenzahl hinter dem Text steht)."""
    ebene: int
    text: str
    seite: str


@dataclass(frozen=True)
class IndexEintrag:
    """Ein Indexeintrag wie im DOCX-Feld XE (Haupt- und Untereintrag, Lesung, „Siehe …“, Seitenbereich, fett/kursiv)."""
    haupt: str
    unter: str = ""
    lesung: str = ""
    lesung_unter: str = ""
    siehe: str = ""
    marke: str = ""
    fett: bool = False
    kursiv: bool = False
