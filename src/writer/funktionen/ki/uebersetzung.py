"""Die Qt-freie Steuerung der Übersetzungsansicht: Verlauf der Sitzung, Sprachen tauschen, wann beim Markieren übersetzt wird.
Grenzwerte, Texte und Einstellungsnamen stehen in ``ressourcen/daten/uebersetzung.json`` und kommen als Werte herein."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Eintrag:
    """Übersetzungseintrag mit Quell- und Zielsprache."""
    quelle: str                          # leer: die Ausgangssprache wird erkannt
    ziel: str
    text: str
    uebersetzung: str


def merken(verlauf: tuple[Eintrag, ...], eintrag: Eintrag, hoechstens: int) -> tuple[Eintrag, ...]:
    """Der neue Eintrag steht vorn; derselbe Text in dieselbe Sprache erscheint nur einmal."""
    rest = tuple(e for e in verlauf if (e.text, e.ziel) != (eintrag.text, eintrag.ziel))
    return (eintrag, *rest)[:hoechstens]


def kurz(eintrag: Eintrag, zeichen: int) -> str:
    """Die Zeile im Verlaufsmenü."""
    text = " ".join(eintrag.text.split())
    if len(text) > zeichen:
        text = text[:zeichen].rstrip() + " …"
    return f"{text}  →  {eintrag.ziel}".replace("&", "&&")


def tauschen(quelle: str, ziel: str) -> tuple[str, str] | None:
    """(Ausgangssprache, Zielsprache) vertauscht; ``None``, solange die Ausgangssprache erst erkannt wird."""
    return (ziel, quelle) if quelle else None


def beim_markieren(an: bool, markiert: str, zuletzt: str, zeichen: int) -> bool:
    """Soll die neue Markierung ohne Knopfdruck übersetzt werden? Nur Wörter und kurze Sätze."""
    return an and bool(markiert.strip()) and markiert != zuletzt and len(markiert) <= zeichen
