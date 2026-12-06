"""Der Ausrichtungstabstopp der Kopf- und Fußzeile in ODT: ein ``text:tab`` und die Tabstopps der Absatzvorlage. Welcher Tabulator der Zeile welche
Marke war, steht in ``lunivo:tabstopps`` („-“: ein gewöhnlicher Tabulator), damit die Marken beim Öffnen wieder entstehen."""
from __future__ import annotations

import re

from core.dokument.kopf_fusszeilen import TABSTOPP_FUELLZEICHEN, TABSTOPP_MARKE, tabstopp_marke, tabstopp_marken

_ANTEIL = {"center": 0.5, "right": 1.0}
_STIL = {"dot": "dotted", "hyphen": "dash", "underscore": "solid", "middleDot": "dotted"}
_ATTRIBUT = "lunivo:tabstopps"
_GEWOEHNLICH = "-"
_TABULATOREN = re.compile(r"\t|" + TABSTOPP_MARKE.pattern)


def stopp_xml(text: str, breite_mm: float) -> tuple[str, str]:
    """(Attribut, Kindelement) für ``style:paragraph-properties``; beides leer ohne Marke."""
    gefunden = tabstopp_marken(text)
    if not gefunden:
        return "", ""
    stopps: dict[str, str] = {}
    for ausrichtung, _bezug, fuellung in gefunden:
        if ausrichtung in _ANTEIL:
            fuell = (f' style:leader-style="{_STIL[fuellung]}" style:leader-text="{TABSTOPP_FUELLZEICHEN[fuellung]}"'
                     if fuellung in _STIL else "")
            stopps[ausrichtung] = f'<style:tab-stop style:position="{breite_mm * _ANTEIL[ausrichtung]:g}mm" style:type="{ausrichtung}"{fuell}/>'
    folge = " ".join(":".join(tabstopp_marken(m.group(0))[0]) if m.group(0) != "\t" else _GEWOEHNLICH for m in _TABULATOREN.finditer(text))
    kinder = "".join(stopps[a] for a in _ANTEIL if a in stopps)
    return f' {_ATTRIBUT}="{folge}"', f"<style:tab-stops>{kinder}</style:tab-stops>" if kinder else ""


def marken_einsetzen(text: str, eigenschaften: dict) -> str:
    """Die Tabulatoren im Text der Reihe nach wieder durch die Marken aus ``lunivo:tabstopps`` ersetzen."""
    folge = (eigenschaften.get(_ATTRIBUT) or "").split()
    if not folge:
        return text
    stuecke = text.split("\t")
    ergebnis = stuecke[0]
    for nr, stueck in enumerate(stuecke[1:]):
        teile = folge[nr].split(":") if nr < len(folge) else []
        ergebnis += (tabstopp_marke(*teile) if len(teile) == 3 else "\t") + stueck
    return ergebnis
