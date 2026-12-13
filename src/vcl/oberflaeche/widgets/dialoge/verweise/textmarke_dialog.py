"""Fenster „Textmarke“: Namen eintragen, hinzufügen, löschen, hingehen. Hier wird nur zusammengesetzt: Daten (``textmarke.json``), Aktionen, Teile
und Raster (``beschriftung_aufbau``), Knopfzeile, Ereignisse und Zustand; alles Fachliche fragt das Fenster beim Framework.

    TextmarkeDialog(parent, verweise).exec()"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.textmarke_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.textmarke_ereignisse import verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.textmarke_zustaende import fuellen


class TextmarkeDialog(PanelFaehig, QDialog):
    """Textmarken des Dokuments."""

    def __init__(self, parent, verweise):
        """Baut TextmarkeDialog auf."""
        super().__init__(parent)
        self.verweise = verweise
        self.daten = lade("textmarke")["textmarke"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        v.addLayout(formular(self.daten["aufbau"], self.teile), 1)
        v.addWidget(knopfzeile(self, schliessen=True))
        fuellen(self)
        verbinden(self)
