"""Anbindung an ``core.layout.drucklayout.ausgabe.linien``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import cache

import core.layout.drucklayout.ausgabe as _k
from framework.schnittstellen.datentypen import fest


def kopflinien() -> tuple[str, ...]:
    """Die Linien unter der Kopfzeile in der Reihenfolge ihres Menüs."""
    return tuple(_k.KOPFLINIEN)


def kopflinie_masse(art: str) -> tuple[float, float]:
    """(Stärke in pt, Höhe in Bildpunkten bei 100 %) der Linie unter der Kopfzeile."""
    breite = _k.kopflinie_breite(art)
    return breite, _k.linien_hoehe(art, breite, _k.PX_JE_PT)


@cache
def stile() -> Mapping[str, tuple[None | Sequence[tuple[float, float] | tuple[int, float]] | bool | str, ...] | tuple[None | Sequence[tuple[float, float]] | bool | str, ...] | tuple[None | Sequence[tuple[int, float]] | bool | str, ...] | tuple[Sequence[tuple[int, float]] | bool | str | tuple[float, float], ...] | tuple[Sequence[tuple[int, float]] | bool | str, ...]]:
    """Linienstile mit Strichmuster."""
    return fest(_k.STILE)
