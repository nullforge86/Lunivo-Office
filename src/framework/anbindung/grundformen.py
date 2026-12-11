"""Anbindung an ``core.geometrie.formenkatalog``: der Formenkatalog des Kerns (Namen, Umrisse, Anpassungswerte), Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

import core.geometrie as _k
from core.geometrie import Rect


@cache
def formenkatalog() -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Der Formenkatalog (Einfügen ▸ Formen): (Gruppe, Formnamen) in der Reihenfolge der Galerie."""
    return tuple((str(g), tuple(str(n) for n in namen)) for g, namen in _k.KATALOG_KATEGORIEN)


def formenkatalog_pfad(name: str, x: float, y: float, breite: float, hoehe: float, adj: Sequence[float] = ()) -> tuple[tuple[str | float, ...], ...] | None:
    """Der Umriss der Katalogform im Rechteck (x, y, breite, hoehe) als Pfadanweisungen; ``None``, wenn es die Form nicht gibt."""
    ops = _k.katalog_pfad(name, Rect(x, y, breite, hoehe), [float(v) for v in adj])
    return None if ops is None else tuple(tuple(o) for o in ops)


def formenkatalog_linie(name: str) -> bool:
    """Ist die Katalogform eine Linie (nur Strich, keine Füllung)?"""
    return bool(_k.katalog_linie(name))


def formenkatalog_vereinigt(name: str) -> bool:
    """Wird die Katalogform als Vereinigung ihrer Teilpfade gezeichnet?"""
    return bool(_k.katalog_vereinigt(name))


@cache
def formenkatalog_anpassung(name: str) -> tuple[tuple[float, ...], tuple[tuple[float, float], ...]]:
    """(Standardwerte, Grenzen) der Anpassungsgriffe der Katalogform; leer, wenn sie keine hat."""
    standard, grenzen = _k.katalog_anpassung(name)
    return tuple(float(v) for v in standard), tuple((float(lo), float(hi)) for lo, hi in grenzen)
