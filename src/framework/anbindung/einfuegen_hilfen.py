"""Anbindung an ``core.objekte.wordart.wordart_galerie``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

import core.objekte.wordart as _k
from framework.schnittstellen.datentypen import fest


@cache
def wordart_vorlagen() -> Sequence[tuple[None | float | str, ...] | tuple[None | int | str, ...] | tuple[float | str, ...]]:
    """Vorlagen für WordArt."""
    return fest(_k.WORDART_VORLAGEN)
