"""Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.linien`` über ``framework.anbindung.linien``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import kopflinie_masse as _fw_kopflinie_masse, kopflinien as _fw_kopflinien, stile_aus_linien
from writer.werte import eigene_kopie


def kopflinien() -> tuple[str, ...]:
    """Linien für Kopfzeilen."""
    return _fw_kopflinien()


def kopflinie_masse(art: str) -> tuple[float, float]:
    """(Stärke in pt, Höhe in Bildpunkten bei 100 %)."""
    return _fw_kopflinie_masse(art)


@cache
def stile():
    """Liefert stile als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(stile_aus_linien())
