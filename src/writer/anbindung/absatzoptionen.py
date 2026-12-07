"""Anbindung der Oberfläche an ``core.formatierung.absatz.absatzoptionen`` über ``framework.anbindung.absatzoptionen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import als_text as _fw_als_text, vorgabe_aus_absatzoptionen, aus_text as _fw_aus_text
from writer.werte import eigene_kopie


@cache
def vorgabe():
    """Liefert vorgabe als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorgabe_aus_absatzoptionen())


def aus_text(text: str) -> dict:
    """Die Absatzoptionen aus ihrer Textform (eigene Kopie)."""
    return eigene_kopie(_fw_aus_text(text))


def als_text(optionen: dict) -> str:
    """Die Absatzoptionen als Text für das Absatzformat."""
    return _fw_als_text(optionen)
