"""Anbindung an ``core.objekte.formen.formen_stile_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

import core.objekte.formen as _k
from framework.schnittstellen.datentypen import fest


@cache
def spalten() -> Sequence[tuple[str, str]]:
    """Spalten der Formenstile."""
    return fest(_k.SPALTEN)


@cache
def zeilen() -> Sequence[str]:
    """Zeilen der Formenstile."""
    return fest(_k.ZEILEN)
