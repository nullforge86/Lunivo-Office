"""Anbindung an ``core.geometrie.freiform``: die Rechnung mit den Punkten einer Freiform (Rollen, Verschieben, Löschen, Einfügen, Umwandeln aus Pfadanweisungen).

Punkte sind Folgen ``(typ, x, y)`` (x, y als Anteil 0..1 des Zeichenrechtecks); jede Funktion liefert unveränderliche Werte, an die Oberfläche geht nie ein Kernobjekt."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

import core.geometrie as _k
from core.geometrie import Rect


def _fest(punkte: Sequence[Sequence[float]]) -> tuple[tuple[float, ...], ...]:
    """Punkte als unveränderliche Tupel."""
    return tuple(tuple(e) for e in punkte)


@cache
def freiform_name() -> str:
    """Name der Freiform."""
    return str(_k.FREIFORM)


@cache
def freiform_typen() -> tuple[int, int, int, int, int]:
    """Die Elementarten in der Reihenfolge Anfang, Gerade, erster Steuerpunkt, zweiter Steuerpunkt, Schließen."""
    return int(_k.M), int(_k.L), int(_k.C), int(_k.D), int(_k.Z)


def freiform_innen(strich: float, breite: float, hoehe: float) -> tuple[float, float, float, float]:
    """Das Zeichenrechteck (x, y, Breite, Höhe) der Form im Bild von breite × hoehe Bildpunkten."""
    x, y, b, h = _k.innen(strich, breite, hoehe)
    return float(x), float(y), float(b), float(h)


def freiform_ops(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float) -> tuple[tuple[str | float, ...], ...]:
    """Die Pfadanweisungen (``("M", x, y)``, ``("L", …)``, ``("C", …)``, ``("Z",)``) der Punkte im Rechteck (x, y, breite, hoehe)."""
    return tuple(tuple(o) for o in _k.pfad_ops(punkte, Rect(x, y, breite, hoehe)))


def freiform_geschlossen(punkte: Sequence[Sequence[float]]) -> bool:
    """Gibt es einen geschlossenen Teilpfad (dann wird gefüllt, sonst nur die Linie gezeichnet)?"""
    return bool(_k.geschlossen(punkte))


def freiform_rollen(punkte: Sequence[Sequence[float]]) -> tuple[str, ...]:
    """Rollen der Punkte (Knoten oder Kurvenpunkt)."""
    return tuple(_k.rollen(punkte))


def freiform_verschieben(punkte: Sequence[Sequence[float]], index: int, x: float, y: float) -> tuple[tuple[float, ...], ...]:
    """Punkt verschieben."""
    return _fest(_k.verschieben(punkte, index, x, y))


def freiform_loeschen(punkte: Sequence[Sequence[float]], index: int) -> tuple[tuple[float, ...], ...] | None:
    """Punkt löschen; ``None``, wenn das nicht geht."""
    neu = _k.loeschen(punkte, index)
    return None if neu is None else _fest(neu)


def freiform_kantenabstand(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float) -> float | None:
    """Abstand (Bildpunkte) von (x, y) zur nächsten Kante oder ``None``, wenn die Form keine Kante hat."""
    k = _k.naechste_kante(punkte, x, y, breite, hoehe)
    return None if k is None else float(k[0])


def freiform_punkt_einfuegen(punkte: Sequence[Sequence[float]], x: float, y: float, breite: float, hoehe: float,
                             toleranz: float) -> tuple[tuple[tuple[float, ...], ...], int] | None:
    """Punkt an der Stelle einfügen; ``None``, wenn dort keine Kante liegt."""
    neu = _k.punkt_einfuegen(punkte, x, y, breite, hoehe, toleranz)
    return None if neu is None else (_fest(neu[0]), int(neu[1]))


def freiform_aus_ops(ops: Sequence[Sequence[str | float]], x: float, y: float, breite: float, hoehe: float) -> tuple[tuple[float, ...], ...]:
    """Die Punktliste zu Pfadanweisungen (``("M", x, y)``, ``("L", …)``, ``("C", …)``, ``("Z",)`` …) im Rechteck (x, y, breite, hoehe)."""
    return _fest(_k.aus_ops(ops, Rect(x, y, breite, hoehe)))
