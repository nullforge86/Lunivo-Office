"""Die Ereignisse der Übersetzungsansicht: Wahl in den Feldern und Meldungen des KI-Dienstes."""
from __future__ import annotations

from .zustaende import laeuft, quelle_gewaehlt, ziel_gewaehlt, ziel_nachziehen


def verbinden(a) -> None:
    """Signale verbinden."""
    a.teile["quelle"].currentIndexChanged.connect(lambda _i: quelle_gewaehlt(a))
    a.teile["ziel"].currentIndexChanged.connect(lambda _i: ziel_gewaehlt(a))
    a.fenster.ki.laeuft.connect(lambda an: laeuft(a, an))
    a.fenster.ki.geaendert.connect(lambda: ziel_nachziehen(a))
