"""Die Aktionen des Fensters „Optionen für Inhaltsverzeichnis“, unter den Namen, die die Knöpfe in ``inhaltsverzeichnis.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_zustaende import eintragen


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"zuruecksetzen": partial(_zuruecksetzen, d)}


def _zuruecksetzen(d) -> None:
    """Die Vorgabe wiederherstellen: die Haken nach den Daten, jede Vorlage mit ihrer eigenen Gliederungsebene."""
    for n, an in d.daten["vorgabe"].items():
        d.teile[n].setChecked(an)
    eintragen(d, None)
