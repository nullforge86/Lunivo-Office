"""Die Ereignisse des Fensters „Optionen für Inhaltsverzeichnis“: Eingaben setzen das ✓, „Formatvorlagen“ gibt die Liste frei."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_zustaende import freigeben, markieren


def verbinden(d) -> None:
    """Ebenenfelder und „Formatvorlagen“ verbinden."""
    for name, feld in d.felder.items():
        feld.textChanged.connect(lambda _t, n=name: markieren(d, n))
    d.teile["aus_vorlagen"].toggled.connect(lambda _an: freigeben(d))
