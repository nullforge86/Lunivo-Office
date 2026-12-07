"""Einstellungen der Funktion „Verweise“: eigene Beschriftungsbezeichnungen."""
from __future__ import annotations

import json
from collections.abc import Sequence

from framework.schnittstellen.programm import Einstellungen

BESCHRIFTUNGEN = "verweise/beschriftungen"


def eigene_beschriftungen(e: Einstellungen) -> tuple[str, ...]:
    """Eigene Beschriftungsarten aus den Einstellungen."""
    try:
        return tuple(str(x) for x in json.loads(e.get(BESCHRIFTUNGEN, "[]") or "[]"))
    except (ValueError, TypeError):
        return ()


def eigene_beschriftungen_setzen(e: Einstellungen, eigene: Sequence[str]) -> None:
    """Eigene Beschriftungsarten in den Einstellungen speichern."""
    e.set(BESCHRIFTUNGEN, json.dumps(list(eigene), ensure_ascii=False))
