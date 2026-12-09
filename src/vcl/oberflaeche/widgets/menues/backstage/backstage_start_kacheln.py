"""Startseite — Schnellaktionen „Dokument / PDF / Präsentation“ als Kacheln in ihrer Formgröße, links gepackt; bei wenig Breite brechen sie um."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QWidget

from dashboard.hauptfenster import neuknoepfe
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL, ICON_KACHEL_GROSS
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.symbole import blatt_symbol
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout


def neu_kacheln(neu: Callable[[], object]) -> QWidget:
    """Die Kacheln; ``neu`` legt ein Dokument an. Anwendungen ohne Editor sind gesperrt, ihr Hinweis sagt, dass er noch fehlt."""
    halter = QWidget()
    fluss = FlussLayout(ABSTAND_MITTEL, links=True)
    halter.setLayout(fluss)
    for n in neuknoepfe():
        fluss.addWidget(werkzeugknopf("kachel", _t("dashboard.kachel." + n.art), symbolbild=blatt_symbol(n.art),
                                      bildgroesse=QSize(ICON_KACHEL_GROSS, ICON_KACHEL_GROSS), rolle="kachel", flach=False, hand=n.bereit,
                                      aktiv=n.bereit, name=_t(n.text), tooltip=_t(n.text) if n.bereit else _t("dashboard.neu.spaeter"),
                                      aktion=neu if n.bereit else None))
    return halter
