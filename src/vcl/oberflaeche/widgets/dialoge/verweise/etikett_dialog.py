"""Fenster „Beschriftung hinzufügen“ (Knopf „Neues Etikett…“ im Fenster „Beschriftung“) wie die Vorlage. Hier wird nur zusammengesetzt:
Daten (``beschriftung.json``), Teile und Raster (``beschriftung_aufbau``), Ereignisse und Zustand.

    d = EtikettDialog(parent)     # if d.exec(): d.bezeichnung()
"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_ereignisse import etikett_verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_zustaende import bezeichnung, etikett_nachziehen


class EtikettDialog(PanelFaehig, QDialog):
    """„Beschriftung hinzufügen“: eine neue Bezeichnung für Beschriftungen."""

    def __init__(self, parent=None):
        """Baut EtikettDialog auf."""
        super().__init__(parent)
        self.daten = lade("beschriftung")["etikett"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, {})
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        self.ok = fussleiste(self, v, ok_text=_t(self.daten["bestaetigen"]))
        etikett_verbinden(self)
        etikett_nachziehen(self)

    def bezeichnung(self) -> str:
        """Die eingegebene Bezeichnung."""
        return bezeichnung(self)
