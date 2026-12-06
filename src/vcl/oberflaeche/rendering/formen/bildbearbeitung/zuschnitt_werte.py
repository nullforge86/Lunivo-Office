"""Zuschnitt eines Bildes als Werte: die Anteile (links, oben, rechts, unten) aus den Angaben lesen."""
from __future__ import annotations


GRENZE = 0.95                                                       # so viel darf höchstens (je Achse) abgeschnitten werden


def zuschnitt_lesen(a: dict) -> tuple[float, float, float, float]:
    """(links, oben, rechts, unten) als Anteile; ohne Zuschnitt (0, 0, 0, 0)."""
    zu = a.get("zu") or (0, 0, 0, 0)
    try:
        l, o, r, u = (max(0.0, min(GRENZE, float(x))) for x in zu)
    except (TypeError, ValueError):
        return 0.0, 0.0, 0.0, 0.0
    if l + r > GRENZE:
        r = max(0.0, GRENZE - l)
    if o + u > GRENZE:
        u = max(0.0, GRENZE - o)
    return l, o, r, u
