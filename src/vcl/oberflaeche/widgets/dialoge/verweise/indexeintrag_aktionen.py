"""Die Aktionen des Fensters „Indexeintrag festlegen“, unter den Namen, die die Knöpfe in ``indexeintrag.json`` nennen: Sie melden dem
Aufrufer, was markiert werden soll; das Dokument ändert der Aufrufer über das Framework."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.dialoge.verweise.indexeintrag_zustaende import eintrag


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"markieren": partial(_markieren, d, False), "alle": partial(_markieren, d, True)}


def _markieren(d, alle: bool) -> None:
    """Den Eintrag an die Markierung setzen lassen, mit ``alle`` an jede Stelle mit demselben Text."""
    d.markieren.emit(eintrag(d), alle)
