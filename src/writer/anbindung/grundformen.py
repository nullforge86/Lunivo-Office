"""Anbindung der Oberfläche an den Formenkatalog des Kerns über ``framework.anbindung.grundformen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

from framework.anbindung import (formenkatalog as _fw_katalog, formenkatalog_anpassung as _fw_anpassung,
                                 formenkatalog_linie as _fw_linie, formenkatalog_pfad as _fw_pfad, formenkatalog_vereinigt as _fw_vereinigt)


@cache
def formenkatalog() -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Der Formenkatalog: (Gruppe, Formnamen) in der Reihenfolge der Galerie."""
    return tuple((str(g), tuple(str(n) for n in namen)) for g, namen in _fw_katalog())


def formenkatalog_pfad(name: str, x: float, y: float, breite: float, hoehe: float, adj: Sequence[float] = ()) -> tuple[tuple[str | float, ...], ...] | None:
    """Der Umriss der Katalogform im Rechteck als Pfadanweisungen des Kerns; ``None``, wenn es die Form nicht gibt."""
    ops = _fw_pfad(name, x, y, breite, hoehe, tuple(adj))
    return None if ops is None else tuple(tuple(o) for o in ops)


def formenkatalog_linie(name: str) -> bool:
    """Ist die Katalogform eine Linie?"""
    return bool(_fw_linie(name))


def formenkatalog_vereinigt(name: str) -> bool:
    """Wird die Katalogform als Vereinigung ihrer Teilpfade gezeichnet?"""
    return bool(_fw_vereinigt(name))


@cache
def formenkatalog_anpassung(name: str) -> tuple[tuple[float, ...], tuple[tuple[float, float], ...]]:
    """(Standardwerte, Grenzen) der Anpassungsgriffe der Katalogform."""
    standard, grenzen = _fw_anpassung(name)
    return tuple(float(v) for v in standard), tuple((float(lo), float(hi)) for lo, hi in grenzen)
