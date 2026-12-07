"""Anbindung der Oberfläche an ``core.tabellen.modell.tabelle_text`` über ``framework.anbindung.tabelle_text``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Sequence
from functools import cache

from framework.anbindung import trenner_aus_tabelle_text, zellen as _fw_zellen
from writer.werte import eigene_kopie


@cache
def trenner():
    """Liefert trenner als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(trenner_aus_tabelle_text())


def zellen(texte: Sequence[str], trenner: str) -> Sequence[Sequence[str]]:
    """Absätze in Zeilen und Zellen teilen. Bei „Absatzmarken“ wird jeder Absatz eine Zeile mit einer Zelle."""
    return eigene_kopie(_fw_zellen(texte, trenner))
