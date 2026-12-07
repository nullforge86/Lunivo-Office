"""Anbindung an ``core.formatierung.absatz.tabfuell``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

import core.formatierung.absatz as _k
from framework.schnittstellen.datentypen import fest


@cache
def fuell() -> Mapping[str, tuple[str, str, str]]:
    """Füllarten der Tabelle."""
    return fest(_k.FUELL)
