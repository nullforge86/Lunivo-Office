"""Die Ereignisse des Fensters „Indizes“: Änderungen der Einstellungen ziehen Freigaben und Seitenansicht nach (``indizes_zustaende``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.indizes_zustaende import auffrischen


def indizes_verbinden(d) -> None:
    """Typ, rechtsbündig, Spalten, Sprache und Füllzeichen erneuern den Zustand."""
    t = d.teile
    t["typ"].idToggled.connect(lambda _i, _an: auffrischen(d))
    t["rechts"].toggled.connect(lambda _an: auffrischen(d))
    t["spalten"].valueChanged.connect(lambda _n: auffrischen(d))
    t["sprache"].currentIndexChanged.connect(lambda _i: auffrischen(d))
    t["fuell"].currentIndexChanged.connect(lambda _i: auffrischen(d))
