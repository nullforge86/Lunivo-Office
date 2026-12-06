"""Zustand des Dokumentschutzes als unveränderliche Übergabetypen (Überprüfen ▸ Bearbeitung einschränken)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Schutzzustand:
    """``art``: leer oder ``lesen``, ``aenderungen``, ``kommentare``, ``formulare``; ``formate``: nur ``vorlagen`` sind erlaubt."""
    art: str = ""
    formate: bool = False
    vorlagen: tuple[str, ...] = ()
    mit_kennwort: bool = False
    freie_bereiche: int = 0
    marke_im_freien_bereich: bool = False


@dataclass(frozen=True)
class FreierBereich:
    """Ein zusammenhängender Bereich, der trotz Schutz bearbeitet werden darf; ``vorschau``: sein Textanfang."""
    nummer: int
    absaetze: int
    vorschau: str


@dataclass(frozen=True)
class Schutzvorlage:
    """Eine Absatzvorlage im Fenster „Formatierungseinschränkungen“."""
    name: str
    integriert: bool
    verwendet: bool
    sperrbar: bool
