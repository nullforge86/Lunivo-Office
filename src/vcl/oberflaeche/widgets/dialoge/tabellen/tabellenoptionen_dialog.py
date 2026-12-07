"""Fenster „Tabellenoptionen“ (Tabelleneigenschaften ▸ Tabelle ▸ Optionen): Zellenbegrenzung und Zellenabstand der ganzen Tabelle."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px


class TabellenoptionenDialog(PanelFaehig, QDialog):
    """Dialog Tabellenoptionen."""
    def __init__(self, parent, polster: float, abstand: float):
        """Baut TabellenoptionenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Tabellenoptionen")
        self._polster, self._abstand = polster, abstand
        v = spalte("standard", self)
        g = FormularGitter()
        self.polster, self.abstand = laengenfeld(polster), laengenfeld(abstand)
        g.breit(abschnittstitel("Zellenbegrenzungen"))
        g.zeile("Abstand zum Text", self.polster)
        g.breit(abschnittstitel("Zellenabstand"))
        g.zeile("Abstand zwischen Zellen", self.abstand)
        v.addLayout(g)
        v.addStretch(1)
        fussleiste(self, v)

    def werte(self) -> tuple[float, float]:
        """Polsterung und Zellabstand."""
        return lies_px(self.polster, self._polster), lies_px(self.abstand, self._abstand)
