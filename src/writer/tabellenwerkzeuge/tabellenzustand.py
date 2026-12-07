"""Tabellenzustand an der Schreibmarke: reicht die Abfrage der Minileiste an das Framework weiter."""
from __future__ import annotations

from framework.befehle.objekte import TABELLE_GEWAEHLT as _GEWAEHLT
from framework.befehle.objekte import ganze_tabelle_gewaehlt as _ganz, tabellen_zustand as _zustand, tabellenmodus as _modus
from writer.werte import unveraenderlich


def tabelle_gewaehlt_zustaende() -> tuple[str, ...]:
    """Liefert tabelle gewaehlt zustaende als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_GEWAEHLT)

def ganze_tabelle_gewaehlt(kennung: int) -> bool:
    """Wahr, wenn die ganze Tabelle gewählt ist."""
    return _ganz(kennung)


def tabellen_zustand(kennung: int) -> str:
    """Zustand der Tabellenauswahl."""
    return _zustand(kennung)


def tabellenmodus(kennung: int, rechtsklick: bool = False, per_griff: bool = False) -> bool:
    """Wahr, wenn die Tabellenwerkzeuge aktiv sind."""
    return _modus(kennung, rechtsklick, per_griff)
