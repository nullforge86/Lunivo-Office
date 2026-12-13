"""Die Ereignisse des Fensters „Querverweis“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_aktionen import melden
from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_zustaende import art_gewaehlt, auffrischen


def verbinden(d) -> None:
    """Verweistyp lädt die Ziele, Auswahl frischt auf, Doppelklick fügt ein."""
    t = d.teile
    t["art"].currentTextChanged.connect(lambda _a: art_gewaehlt(d))
    t["auf"].currentIndexChanged.connect(lambda _i: auffrischen(d))
    t["liste"].currentRowChanged.connect(lambda _i: auffrischen(d))
    t["liste"].itemDoubleClicked.connect(lambda _it: melden(d))
