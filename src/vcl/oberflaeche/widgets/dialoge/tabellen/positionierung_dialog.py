"""Fenster „Tabellenposition“ (Tabelleneigenschaften ▸ Textumbruch Umgebend ▸ Positionierung): Lage der frei platzierten Tabelle."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px


class TabellenpositionDialog(PanelFaehig, QDialog):
    """Dialog zur Tabellenposition."""
    def __init__(self, parent, x: float, y: float):
        """Baut TabellenpositionDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Tabellenposition")
        self._x, self._y = x, y
        v = spalte("standard", self)
        g = FormularGitter()
        self.x, self.y = laengenfeld(x), laengenfeld(y)
        g.breit(abschnittstitel("Abstand vom Satzspiegel"))
        g.zeile("Von links", self.x)
        g.zeile("Von oben", self.y)
        v.addLayout(g)
        v.addStretch(1)
        fussleiste(self, v)

    def werte(self) -> tuple[float, float]:
        """Waagrechte und senkrechte Position."""
        return lies_px(self.x, self._x), lies_px(self.y, self._y)
