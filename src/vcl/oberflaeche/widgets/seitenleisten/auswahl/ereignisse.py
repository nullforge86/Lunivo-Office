"""Die Ereignisse des Auswahlbereichs: Klick, Häkchen und Wahl in der Liste."""
from __future__ import annotations

from .aktionen import haken_geaendert
from .anschluss import markieren
from .zustaende import knoepfe_nachziehen


def verbinden(a) -> None:
    """Signale verbinden."""
    liste = a.teile["liste"]
    liste.itemClicked.connect(lambda eintrag: markieren(a.ed, eintrag))
    liste.itemChanged.connect(lambda eintrag: haken_geaendert(a, eintrag))
    liste.currentItemChanged.connect(lambda *_: knoepfe_nachziehen(a))
