"""Fenster „Quelle“: Typ und Angaben einer Literaturquelle eingeben oder ändern. Hier wird nur zusammengesetzt: Daten (``quellen.json``), Teile und
Raster (``beschriftung_aufbau``), Knopfzeile und Zustand.

    d = QuelleDialog(parent, q)      # q: die zu ändernde Quelle, ohne sie ein leeres Fenster
    if d.exec(): d.ergebnis()        # typ, autor, titel, jahr, verlag, ort, url"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.quelle_zustaende import ergebnis, fuellen


class QuelleDialog(PanelFaehig, QDialog):
    """Erfassen einer Literaturquelle."""

    def __init__(self, parent, q=None):
        """``q``: die zu ändernde Quelle (aus ``quellen()``); ohne sie ein leeres Fenster für eine neue."""
        super().__init__(parent)
        self.daten = lade("quellen")["quelle"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, {})
        v.addLayout(formular(self.daten["aufbau"], self.teile))
        v.addWidget(knopfzeile(self))
        fuellen(self, q)

    def ergebnis(self) -> dict:
        """Angaben der Quelle."""
        return ergebnis(self)
