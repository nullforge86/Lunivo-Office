"""Fenster „Formel“ der Tabellentools: Formel (z. B. ``=SUM(ABOVE)``), Zahlenformat und Funktion einfügen."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

_FORMATE = (("Standard", None), ("0", 0), ("0,00", 2))


class TabellenFormelDialog(PanelFaehig, QDialog):
    """``vorschlag``: die vorbelegte Formel; ``funktionen`` und ``richtungen``: die Namen, die eine Formel bilden."""

    def __init__(self, parent, vorschlag: str, funktionen, richtungen):
        """Baut TabellenFormelDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Formel")
        self._richtungen = tuple(richtungen)
        v = spalte("standard", self)
        g = FormularGitter()
        g.breit(abschnittstitel("Formel"))
        self.formel = zeilenfeld("standard", vorschlag, name="Formel")
        g.breit(self.formel)
        self.format = Auswahlfeld()
        for name, stellen in _FORMATE:
            self.format.addItem(name, stellen)
        g.zeile("Zahlenformat", self.format)
        self.funktion = Auswahlfeld()
        self.funktion.addItem("(wählen)", "")
        for name in funktionen:
            self.funktion.addItem(name, name)
        g.zeile("Funktion einfügen", self.funktion)
        self.bereich = Auswahlfeld()
        for name in self._richtungen:
            self.bereich.addItem(name, name)
        g.zeile("Bereich", self.bereich)
        v.addLayout(g)
        v.addStretch(1)
        self.funktion.currentIndexChanged.connect(lambda _i: self._zusammensetzen())
        self.bereich.currentIndexChanged.connect(lambda _i: self._zusammensetzen())
        fussleiste(self, v)

    def _zusammensetzen(self) -> None:
        """Formel aus Funktion und Bereich bilden."""
        if self.funktion.currentData():
            self.formel.setText(f"={self.funktion.currentData()}({self.bereich.currentData()})")

    def werte(self) -> tuple:
        """(Formeltext, Nachkommastellen oder ``None``)"""
        return self.formel.text().strip(), self.format.currentData()
