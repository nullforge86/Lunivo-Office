"""Anbindung der Oberfläche an ``core.tabellen.formatierung.tabellenstil`` über ``framework.anbindung.tabellenstil``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import zeilengrund as _fw_zeilengrund, vorlagen_aus_tabellenstil
from writer.werte import eigene_kopie


@cache
def vorlagen():
    """Liefert vorlagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorlagen_aus_tabellenstil())


def zeilengrund(r: int, kopf: bool, kopf_fill: str, streifen_fill: str) -> str:
    """Hintergrundfarbe der Zeile ``r``: Kopfzeile, jede zweite Zeile darunter als Streifen, sonst keine (leer)."""
    return _fw_zeilengrund(r, kopf, kopf_fill, streifen_fill)
