"""Reiter des Fensters „Seite einrichten“ (Seitenränder, Papier, Layout, Spalten) im Raster der Druckeinstellungen: Teile und ``formular`` kommen
aus ``dialoge.dokument`` (Beschriftungsspalte links, Felder rechts, Trennlinien zwischen den Gruppen), die Reiterleiste ist dieselbe wie dort.
Was in welchem Reiter steht, sagt ``ressourcen/daten/seite_einrichten.json``."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import beschriftung_teilen, spalte
from vcl.oberflaeche.widgets.dialoge.dokument import formular


def reiter(reiter_daten: list, teile_: Mapping[str, QWidget]) -> AngepassteReiter:
    """Die Reiter des Fensters, jeder mit dem Raster seines Aufbaus; alle teilen eine Beschriftungsspalte (die Felder springen beim Wechsel nicht)."""
    r = AngepassteReiter()
    r.setDocumentMode(True)                                                   # wie die Reiter der Druckeinstellungen: ohne Kasten um die Seite
    r.gleich_hoch = True                                                      # „Abbrechen“ und „OK“ darunter springen beim Reiterwechsel nicht
    gitter = []
    for seite in reiter_daten:
        w = QWidget()
        s = spalte("oben", w)                                                 # die Seitenkanten gibt die umgebende Spalte vor
        gitter.append(formular(seite["aufbau"], teile_))
        s.addLayout(gitter[-1])
        s.addStretch(1)
        r.addTab(w, _t(seite["titel"]))
    beschriftung_teilen(*gitter)
    return r
