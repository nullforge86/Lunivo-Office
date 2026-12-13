"""Die Ereignisse der Fenster „Beschriftung“, „Beschriftung hinzufügen“ und „Nummerierung der Beschriftung“: Änderungen der Felder ziehen
den Zustand nach (``beschriftung_zustaende``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_zustaende import etikett_nachziehen, nummerierung_nachziehen, vorspann


def beschriftung_verbinden(d) -> None:
    """Bezeichnung und Haken erneuern den Vorspann."""
    t = d.teile
    t["label"].currentTextChanged.connect(lambda _x: vorspann(d))
    t["ohne"].toggled.connect(lambda _a: vorspann(d))
    t["dicht"].toggled.connect(lambda _a: vorspann(d))


def etikett_verbinden(d) -> None:
    """Eingabe gibt „Bestätigen“ frei."""
    d.teile["feld"].textChanged.connect(lambda _x: etikett_nachziehen(d))


def nummerierung_verbinden(d) -> None:
    """Format, Trennzeichen und Haken erneuern Freigabe und Beispiel."""
    t = d.teile
    t["format"].currentIndexChanged.connect(lambda _i: nummerierung_nachziehen(d))
    t["trenner"].currentIndexChanged.connect(lambda _i: nummerierung_nachziehen(d))
    t["kapitel"].toggled.connect(lambda _a: nummerierung_nachziehen(d))
