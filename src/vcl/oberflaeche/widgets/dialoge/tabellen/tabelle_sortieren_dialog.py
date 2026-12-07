"""Fenster „Tabelle sortieren“: nach welcher Spalte und in welcher Reihenfolge."""
from __future__ import annotations

from PySide6.QtWidgets import QButtonGroup, QDialog

from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


class TabelleSortierenDialog(PanelFaehig, QDialog):
    """Dialog Tabelle sortieren."""
    def __init__(self, parent, spalten: int, spalte_vorgabe: int):
        """Baut TabelleSortierenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Tabelle sortieren")
        v = spalte("standard", self)
        g = FormularGitter()
        g.breit(abschnittstitel("Sortieren nach"))
        self.spalte = Auswahlfeld()
        for i in range(spalten):
            self.spalte.addItem(f"Spalte {i + 1}", i)
        self.spalte.setCurrentIndex(max(0, self.spalte.findData(spalte_vorgabe)))
        g.zeile("Spalte", self.spalte)
        self.ordnung = QButtonGroup(self)
        self.auf, self.ab = option("standard", "Auf&steigend"), option("standard", "A&bsteigend")
        self.ordnung.addButton(self.auf, 0); self.ordnung.addButton(self.ab, 1); self.auf.setChecked(True)
        g.breit(self.auf); g.breit(self.ab)
        v.addLayout(g)
        v.addStretch(1)
        fussleiste(self, v)

    def werte(self) -> tuple[int, bool]:
        """(Spalte, aufsteigend)"""
        return self.spalte.currentData(), self.auf.isChecked()
