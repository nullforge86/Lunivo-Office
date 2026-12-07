"""Der Ausrichtungstabstopp in Kopf- und Fußzeile: ein Tabulator, der an einen festen Platz der Zeile springt (links, Mitte, rechts) und seine
Strecke mit Füllzeichen versehen kann. Im Text der Zeile steht er als Marke, die Werte sind die von DOCX (``w:ptab``):

    marke("center", "margin", "dot")      # "{PTAB:center:margin:dot}"
    aufloesen(text, 600.0)                # (Text mit Tabulatoren, Tabstopps, Füllzeichen) oder None ohne Marke
"""
from __future__ import annotations

import re

from core.formatierung.absatz import FUELL

TAB = "\t"
AUSRICHTUNGEN = ("left", "center", "right")
BEZUEGE = ("margin", "indent")                       # Seitenrand oder Einzug; Kopf- und Fußzeilen haben keinen eigenen Einzug
FUELLZEICHEN = {docx: zeichen for _name, zeichen, docx in FUELL.values()}            # DOCX-Wert → Zeichen, wie bei den Tabstopps des Absatzes
INHALT = r"PTAB:(?:left|center|right):(?:margin|indent):(?:none|dot|hyphen|underscore|middleDot)"      # die Marke ohne Klammern
MARKE = re.compile(r"\{(" + INHALT + r")\}")
STANDARDABSTAND = 48.0                               # Tabulatoren ohne Ziel: halber Zoll in Bildpunkten
_ART = {"left": 0, "center": 2, "right": 1}          # Art des Tabstopps im Textsatz
_ANTEIL = {"left": 0.0, "center": 0.5, "right": 1.0}
_SPIEL = 0.05                                        # der rechte Stopp liegt knapp vor dem Rand, damit die Zeile nicht umbricht


def marke(ausrichtung: str, bezug: str = "margin", fuellung: str = "none") -> str:
    """Marke für einen Tabstopp aus Ausrichtung, Bezug und Füllung."""
    ausrichtung = ausrichtung if ausrichtung in AUSRICHTUNGEN else "left"
    bezug = bezug if bezug in BEZUEGE else "margin"
    return "{PTAB:%s:%s:%s}" % (ausrichtung, bezug, fuellung if fuellung in FUELLZEICHEN else "none")


def marken(text: str) -> list[tuple[str, str, str]]:
    """(Ausrichtung, Bezug, Füllung) jeder Marke in Reihenfolge."""
    return [tuple(m.group(1).split(":")[1:]) for m in MARKE.finditer(text)]


def ohne_marken(text: str) -> str:
    """Der Text mit gewöhnlichen Tabulatoren anstelle der Marken."""
    return MARKE.sub(TAB, text)


def aufloesen(text: str, breite: float) -> tuple[str, tuple, dict] | None:
    """(Text, Tabstopps, Füllzeichen je Stopp) für den Textsatz über die Zeilenbreite ``breite``; ``None``, wenn der Text keine Marke hat."""
    gefunden = marken(text)
    if not gefunden:
        return None
    stopps: dict[float, int] = {}
    fuellung: dict[float, str] = {}
    for ausrichtung, _bezug, fuell in gefunden:
        platz = max(0.0, breite * _ANTEIL[ausrichtung] - (_SPIEL if ausrichtung == "right" else 0.0))
        stopps[platz] = _ART[ausrichtung]
        if FUELLZEICHEN[fuell]:
            fuellung[platz] = FUELLZEICHEN[fuell]
    return ohne_marken(text), tuple(sorted(stopps.items())), fuellung
