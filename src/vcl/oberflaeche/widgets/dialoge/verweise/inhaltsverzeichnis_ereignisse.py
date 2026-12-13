"""Die Ereignisse des Fensters „Inhaltsverzeichnis“: Änderungen der Einstellungen ziehen Freigaben und Seitenansicht nach."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_zustaende import auffrischen


def verbinden(d) -> None:
    """Haken, Füllzeichen und Ebenen erneuern den Zustand."""
    t = d.teile
    for n in d.daten["haken"]:
        t[n].toggled.connect(lambda _an: auffrischen(d))
    t["fuell"].currentIndexChanged.connect(lambda _i: auffrischen(d))
    t["ebenen"].valueChanged.connect(lambda _n: auffrischen(d))
