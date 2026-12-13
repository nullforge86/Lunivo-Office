"""Die Aktionen des Fensters „Seite einrichten“, unter den Namen, die Kacheln und Knöpfe in ``seite_einrichten.json`` nennen, und die Prüfung
vor dem Übernehmen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtWidgets import QMessageBox

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_zustaende import (ausrichtung, gueltig, zeilennummern_angaben,
    zeilennummern_uebernehmen)
from vcl.oberflaeche.widgets.dialoge.seite.zeilennummern_dialog import ZeilennummernDialog
from writer.werkzeugleisten.seitenlayout import SeitenlayoutWerte


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Kacheln und Knöpfe zu ihren Aktionen."""
    return {"hoch": partial(ausrichtung, d, False), "quer": partial(ausrichtung, d, True), "zeilennummern": partial(_zeilennummern, d)}


def _zeilennummern(d) -> None:
    """Das vorhandene Fenster „Zeilennummer-Optionen“ öffnen; die Wahl gilt für die bearbeitete Seite."""
    z = ZeilennummernDialog(d, zeilennummern_angaben(d), arten=SeitenlayoutWerte.ZEILENNUMMERN_FENSTERARTEN,
                            grenzen=SeitenlayoutWerte.ZEILENNUMMERN_GRENZEN)
    if z.exec():
        zeilennummern_uebernehmen(d, z.ergebnis())


def annehmen(d) -> bool:
    """Wahr, wenn die Ränder Platz für Text lassen; sonst ein Hinweis."""
    if gueltig(d):
        return True
    QMessageBox.warning(d, _t(d.daten["titel"]), _t(d.daten["zu_eng"]))
    return False
