"""Anbindung an ``core.dokument.dokument``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from functools import cache

import core.dokument as _k
from framework.schnittstellen.datentypen import fest


@cache
def aufzaehlungen() -> tuple[str, str, str, str]:
    """Zeichen der Aufzählungsebenen."""
    return fest(_k.AUFZAEHLUNGEN)


@cache
def listen_ebenen() -> int:
    """Anzahl der Listenebenen."""
    return fest(_k.LISTEN_EBENEN)
