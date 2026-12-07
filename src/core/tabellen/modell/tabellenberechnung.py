"""Rechnen in Tabellen: Zahlen aus Zelltexten lesen, Formeln wie ``=SUM(ABOVE)`` auswerten, Ergebnisse als Text schreiben. Reine Funktionen."""
from __future__ import annotations

import math
import re
from collections.abc import Sequence

FUNKTIONEN = ("SUM", "AVERAGE", "MAX", "MIN", "COUNT", "PRODUCT")
RICHTUNGEN = ("ABOVE", "BELOW", "LEFT", "RIGHT")
_FORMEL = re.compile(r"^\s*=\s*([A-Za-z]+)\s*\(\s*([A-Za-z]+)\s*\)\s*$")
_ZAHL = re.compile(r"[-+]?\d[\d.'  ]*(?:,\d+)?|[-+]?,\d+")
_ENGLISCH = re.compile(r"^[-+]?\d+\.\d+$")


def zahl(text: str) -> float | None:
    """Die Zahl einer Zelle (deutsche Schreibweise „1.234,5“, auch „1234.5“; Währungs- und Prozentzeichen zählen nicht) oder ``None``."""
    roh = re.sub(r"[€$%]|EUR", "", text or "").strip()
    if not roh:
        return None
    if _ENGLISCH.match(roh) and not re.match(r"^[-+]?\d{1,3}\.\d{3}$", roh):
        return float(roh)
    if not _ZAHL.fullmatch(roh):
        return None
    try:
        return float(re.sub(r"[.'  ]", "", roh).replace(",", "."))
    except ValueError:
        return None


def rechne(funktion: str, werte: Sequence[float]) -> float:
    """Tabellenfunktion (SUM, AVERAGE, COUNT, MIN, MAX …) auf die Werte anwenden."""
    if funktion == "COUNT":
        return float(len(werte))
    if not werte:
        return 0.0
    if funktion == "SUM":
        return math.fsum(werte)
    if funktion == "AVERAGE":
        return math.fsum(werte) / len(werte)
    if funktion == "MAX":
        return max(werte)
    if funktion == "MIN":
        return min(werte)
    return math.prod(werte)


def formel_lesen(formel: str) -> tuple[str, str] | None:
    """``(Funktion, Richtung)`` einer Formel wie ``=SUM(ABOVE)`` oder ``None``."""
    m = _FORMEL.match(formel or "")
    if m is None:
        return None
    funktion, richtung = m.group(1).upper(), m.group(2).upper()
    return (funktion, richtung) if funktion in FUNKTIONEN and richtung in RICHTUNGEN else None


def stellen_in_richtung(zeilen: int, spalten: int, zeile: int, spalte: int, richtung: str) -> tuple[tuple[int, int], ...]:
    """Die Gitterstellen von der Zelle (``zeile``, ``spalte``) aus in ``richtung``."""
    if richtung == "ABOVE":
        return tuple((z, spalte) for z in range(zeile))
    if richtung == "BELOW":
        return tuple((z, spalte) for z in range(zeile + 1, zeilen))
    if richtung == "LEFT":
        return tuple((zeile, s) for s in range(spalte))
    return tuple((zeile, s) for s in range(spalte + 1, spalten))


def ergebnis_text(wert: float, stellen: int | None = None) -> str:
    """Das Ergebnis in deutscher Schreibweise; ohne ``stellen`` so kurz wie möglich (höchstens sechs Nachkommastellen)."""
    if stellen is None:
        text = f"{wert:.6f}".rstrip("0").rstrip(".")
    else:
        text = f"{wert:.{stellen}f}"
    return ("0" if text in ("-0", "") else text).replace(".", ",")
