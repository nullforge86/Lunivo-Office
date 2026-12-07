"""Stellen im Rohtext eines Dokuments (jede Textstelle ein Zeichen, Absätze durch ein Zeichen getrennt) und ihre ``Position``."""
from __future__ import annotations

from core.dokument.dokument import Dokument, Position


def offset_zu_position(dok: Dokument, offset: int) -> Position:
    """Die Textstelle zu einer Stelle im Rohtext (hinter dem Ende: das Dokumentende)."""
    n = 0
    letzter = None
    for a in dok.absaetze():
        if offset <= n + a.laenge:
            return Position(a.id, max(0, offset - n))
        n += a.laenge + 1
        letzter = a
    return Position(letzter.id, letzter.laenge)


def position_zu_offset(dok: Dokument, pos: Position) -> int:
    """Position als Zeichenversatz im gesamten Rohtext."""
    n = 0
    for a in dok.absaetze():
        if a.id == pos.absatz_id:
            return n + pos.versatz
        n += a.laenge + 1
    return n
