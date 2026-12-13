"""Die Aktionen des Fensters „Querverweis“."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_zustaende import ergebnis


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Aktionen."""
    return {"melden": partial(melden, d)}


def melden(d) -> None:
    """Einfügen melden; das Fenster bleibt offen, „Abbrechen“ heißt danach „Schließen“."""
    ziel, wie = ergebnis(d)
    if ziel is None:
        return
    t = d.teile
    d.einfuegen.emit(ziel, wie, t["link"].isChecked(), t["oben_unten"].isEnabled() and t["oben_unten"].isChecked())
    d.zeile.abbrechen.setText(_t(d.daten["schliessen"]))
