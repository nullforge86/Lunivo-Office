"""Fenster „Quellen verwalten“: Liste der Quellen mit „Neu …“, „Bearbeiten …“, „Löschen“ und „Zitat einfügen“. Hier wird nur zusammengesetzt:
Daten (``quellen.json``), Aktionen, Teile und Raster (``beschriftung_aufbau``), Knopfzeile und Zustand; die Quellen kommen vom Framework.

    QuellenDialog(parent, verweise).exec()"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.quellen_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.quellen_zustaende import fuellen


class QuellenDialog(PanelFaehig, QDialog):
    """Quellenverwaltung."""

    def __init__(self, parent, verweise):
        """Baut QuellenDialog auf."""
        super().__init__(parent)
        self.verweise = verweise
        self.daten = lade("quellen")["quellen"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        v.addLayout(formular(self.daten["aufbau"], self.teile), 1)
        v.addWidget(knopfzeile(self, schliessen=True))
        fuellen(self)
