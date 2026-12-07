"""Fenster „Zellen teilen“: in wie viele Spalten und Zeilen die Zelle geteilt wird."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QSpinBox

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, spalte

_HOECHSTENS = 20


class ZellenTeilenDialog(PanelFaehig, QDialog):
    """Dialog Zellen teilen."""
    def __init__(self, parent):
        """Baut ZellenTeilenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Zellen teilen")
        v = spalte("standard", self)
        g = FormularGitter()
        self.spalten, self.zeilen = QSpinBox(), QSpinBox()
        for feld, wert in ((self.spalten, 2), (self.zeilen, 1)):          # Vorgabe der Vorlage: zwei Spalten, eine Zeile
            feld.setRange(1, _HOECHSTENS); feld.setValue(wert)
        g.zeile("&Spaltenanzahl:", self.spalten)
        g.zeile("&Zeilenanzahl:", self.zeilen)
        v.addLayout(g)
        v.addStretch(1)
        fussleiste(self, v)

    def werte(self) -> tuple[int, int]:
        """Spalten- und Zeilenzahl."""
        return self.spalten.value(), self.zeilen.value()
