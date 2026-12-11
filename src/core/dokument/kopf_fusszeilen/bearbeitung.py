"""Text der Kopf- und Fußzeile beim Schreiben auf dem Blatt: jedes Feld (Seitennummer, Seitenanzahl, Ausrichtungstabstopp) ist dort ein einzelnes
Zeichen aus dem privaten Bereich von Unicode, damit Schreibmarke, Löschen und Markieren es als Ganzes behandeln.

    e = bearbeitungstext("Seite {PAGE} von {PAGES}")   # Felder als je ein Zeichen
    speichertext(e)                                     # zurück: "Seite {PAGE} von {PAGES}"
    feld_anzeige(e, "3", "12")                          # je Zeichen, was das Blatt zeigt: …, "3", …, "12"
"""
from __future__ import annotations

import re

from .tabstopp import AUSRICHTUNGEN, BEZUEGE, FUELLZEICHEN, TAB, marke

SEITE, SEITEN = "{PAGE}", "{PAGES}"
_FELDER = [SEITE, SEITEN] + [marke(a, b, f) for a in AUSRICHTUNGEN for b in BEZUEGE for f in FUELLZEICHEN]
_ZEICHEN = {f: chr(0xE000 + i) for i, f in enumerate(_FELDER)}
_FELD = {z: f for f, z in _ZEICHEN.items()}
_MUSTER = re.compile("|".join(re.escape(f) for f in _FELDER))


def bearbeitungstext(text: str) -> str:
    """Der gespeicherte Text mit jedem Feld als einem Zeichen."""
    return _MUSTER.sub(lambda m: _ZEICHEN[m.group(0)], text)


def speichertext(text: str) -> str:
    """Der Bearbeitungstext mit jedem Feld wieder in seiner Schreibweise."""
    return "".join(_FELD.get(c, c) for c in text)


def feld_anzeige(text: str, zahl: str, gesamt: str) -> list[str]:
    """Je Zeichen des Bearbeitungstextes, was das Blatt dort zeigt: Seitennummer ``zahl``, Seitenanzahl ``gesamt``, Tabulator, sonst das Zeichen."""
    anzeige = {_ZEICHEN[SEITE]: zahl, _ZEICHEN[SEITEN]: gesamt}
    return [anzeige.get(c, TAB if c in _FELD else c) for c in text]
