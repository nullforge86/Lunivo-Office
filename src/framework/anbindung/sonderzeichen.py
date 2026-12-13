"""Anbindung an ``core.text.sonderzeichen``: reine Daten des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

import core.text as _k
from framework.schnittstellen.datentypen import fest


@cache
def sonderzeichen_liste() -> Sequence[tuple[str, str, str]]:
    """Sonderzeichen des Fensters „Symbol“: Kennung, eingefügtes Zeichen und Bild in der Liste."""
    return fest(_k.SONDERZEICHEN)


@cache
def unicode_bloecke() -> Sequence[tuple[str, int, int]]:
    """Unicode-Blöcke des Feldes „Subset“ in Unicode-Reihenfolge: Kennung, erster und letzter Code."""
    return fest(_k.UNICODE_BLOECKE)
