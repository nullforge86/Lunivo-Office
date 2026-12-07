"""Dialog „Beschriftungsnummerierung“: Schreibweise der Nummer. Kapitelnummern kennt Lunivo noch nicht (grau)."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QWidget

from writer.anbindung import nummerierungsformate
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.verweise.dialog_hilfen import titel as _titel


class NummerierungDialog(PanelFaehig, QDialog):
    """„Beschriftungsnummerierung“: Schreibweise der Nummer. Kapitelnummern kennt Lunivo noch nicht (grau)."""

    def __init__(self, parent=None, zahl: str = "arabisch"):
        """Baut NummerierungDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Beschriftungsnummerierung")
        v = _spalte("standard", self)
        self.format = Auswahlfeld(); self.format.setAccessibleName("Format")
        for k, t in nummerierungsformate():
            self.format.addItem(t, k)
        self.format.setCurrentIndex(max(0, self.format.findData(zahl)))
        fw = QWidget(); fg = FormularGitter(fw)
        kapitel = haken("standard", "&Kapitelnummer einbeziehen", aktiv=False)
        fg.zeile(_titel("&Format:", self.format), self.format); fg.breit(kapitel); v.addWidget(fw)
        fussleiste(self, v)

    def zahl(self) -> str:
        """Gewähltes Zahlenformat."""
        return self.format.currentData()
