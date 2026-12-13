"""Die Ereignisse des Fensters „Seite einrichten“: Papierformat, Breite und Höhe ziehen einander nach (``seite_einrichten_zustaende``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_zustaende import masse_nachziehen, papier_gewaehlt


def seite_einrichten_verbinden(d) -> None:
    """Ein gewähltes Format setzt die Maße; geänderte Maße zeigen Format und Ausrichtung."""
    t = d.teile
    t["papier"].currentIndexChanged.connect(lambda _i: papier_gewaehlt(d))
    for n in ("breite", "hoehe"):
        t[n].valueChanged.connect(lambda _w: masse_nachziehen(d))
