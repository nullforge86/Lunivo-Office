"""Anbindung der Oberfläche an ``core.geometrie.freiform`` über ``framework.anbindung.freiform``: Rechnen mit den Punkten einer Freiform, Ergebnisse als eigene Listen der Oberfläche."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

from framework.anbindung import (freiform_aus_ops as _fw_aus_ops, freiform_geschlossen as _fw_geschlossen, freiform_innen as _fw_innen,
                                 freiform_kantenabstand as _fw_kantenabstand, freiform_loeschen as _fw_loeschen, freiform_name as _fw_name,
                                 freiform_ops as _fw_ops, freiform_punkt_einfuegen as _fw_einfuegen, freiform_rollen as _fw_rollen,
                                 freiform_typen as _fw_typen, freiform_verschieben as _fw_verschieben)


@cache
def freiform_name() -> str:
    """Anzeigename der Freiform."""
    return str(_fw_name())


@cache
def freiform_typen() -> tuple[int, int, int, int, int]:
    """Die Elementarten: Anfang, Gerade, erster Steuerpunkt, zweiter Steuerpunkt, Schließen."""
    return tuple(int(t) for t in _fw_typen())


def freiform_innen(strich: float, breite: float, hoehe: float) -> tuple[float, float, float, float]:
    """Innenmaß der Freiform bei gegebener Strichstärke."""
    return tuple(float(v) for v in _fw_innen(strich, breite, hoehe))


def freiform_ops(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float) -> list[tuple[str | float, ...]]:
    """Zeichenoperationen der Freiform aus ihren Punkten."""
    return [tuple(o) for o in _fw_ops(punkte, x, y, breite, hoehe)]


def freiform_geschlossen(punkte: Sequence[Sequence[float]]) -> bool:
    """Wahr, wenn die Freiform geschlossen ist."""
    return bool(_fw_geschlossen(punkte))


def freiform_rollen(punkte: Sequence[Sequence[float]]) -> list[str]:
    """Rollen der Punkte (Ecke, Kurve, Steuerpunkt)."""
    return [str(r) for r in _fw_rollen(punkte)]


def freiform_verschieben(punkte: Sequence[Sequence[float]], index: int, x: float, y: float) -> list[list[float]]:
    """Punkt der Freiform verschieben."""
    return [list(e) for e in _fw_verschieben(punkte, index, x, y)]


def freiform_loeschen(punkte: Sequence[Sequence[float]], index: int) -> list[list[float]] | None:
    """Punkt der Freiform löschen; ``None``, wenn nicht möglich."""
    neu = _fw_loeschen(punkte, index)
    return None if neu is None else [list(e) for e in neu]


def freiform_kantenabstand(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float) -> float | None:
    """Abstand des Punktes zur nächsten Kante der Freiform."""
    return _fw_kantenabstand(punkte, x, y, breite, hoehe)


def freiform_punkt_einfuegen(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float,
                             toleranz: float) -> tuple[list[list[float]], int] | None:
    """Punkt auf der Kante einfügen; liefert Punkte und Index."""
    neu = _fw_einfuegen(punkte, x, y, breite, hoehe, toleranz)
    return None if neu is None else ([list(e) for e in neu[0]], int(neu[1]))


def freiform_aus_ops(ops: Sequence[Sequence[str | float]], x: float, y: float, breite: float, hoehe: float) -> list[list[float]]:
    """Punkte der Freiform aus Zeichenoperationen."""
    return [list(e) for e in _fw_aus_ops(ops, x, y, breite, hoehe)]
