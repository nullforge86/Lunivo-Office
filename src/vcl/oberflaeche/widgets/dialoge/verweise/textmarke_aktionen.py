"""Die Aktionen des Fensters „Textmarke“, unter den Namen, die die Knöpfe in ``textmarke.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtWidgets import QMessageBox

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.verweise.textmarke_zustaende import fuellen


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"hinzufuegen": partial(_hinzufuegen, d), "loeschen": partial(_loeschen, d), "gehe": partial(gehe, d)}


def _melden(d, art: str) -> None:
    """Hinweis aus den Meldungen der Daten."""
    m = d.daten["meldungen"]
    QMessageBox.information(d, _t(m["titel"]), _t(m[art]))


def _hinzufuegen(d) -> None:
    """Textmarke mit dem eingetragenen Namen an der Markierung setzen."""
    n = d.teile["name"].text().strip()
    if not d.verweise.lesezeichen_name_gueltig(n):
        _melden(d, "ungueltig")
        return
    if not d.verweise.lesezeichen_setzen(n):
        _melden(d, "keine_stelle")
        return
    fuellen(d)


def _loeschen(d) -> None:
    """Gewählte Textmarke löschen."""
    it = d.teile["liste"].currentItem()
    if it:
        d.verweise.lesezeichen_loeschen(it.text()); fuellen(d)


def gehe(d) -> None:
    """Zur gewählten Textmarke springen."""
    it = d.teile["liste"].currentItem()
    if it:
        d.verweise.lesezeichen_gehe(it.text())
