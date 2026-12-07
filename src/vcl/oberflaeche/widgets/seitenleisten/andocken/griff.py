"""Der Griff über der Randleiste: Symbol und Texte aus ``ressourcen/daten/seitenleiste.json``, Bau aus dem Knopfbaustein."""
from __future__ import annotations

from PySide6.QtWidgets import QToolButton

from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_KNOPF_SCHIENE
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


def griff_bauen(daten: dict) -> QToolButton:
    """Griffknopf zum Lösen."""
    text = _t(daten["loesen"])
    return werkzeugknopf("fest", symbol=daten["symbol"], symbol_merken=True, tooltip=text, name=text, groesse=GROESSE_KNOPF_SCHIENE, flach=True, hand=True)


def griff_beschriften(griff: QToolButton, daten: dict, schwebt: bool) -> None:
    """Beschriftung je nach Zustand."""
    text = _t(daten["andocken" if schwebt else "loesen"])
    griff.setToolTip(text)
    griff.setAccessibleName(text)
