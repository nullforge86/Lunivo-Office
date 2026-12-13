"""Fenster „Nummerierung der Beschriftung“ wie die Vorlage. Hier wird nur zusammengesetzt: Daten (``beschriftung.json``), Teile und Raster
(``beschriftung_aufbau``), Ereignisse und Zustand.

    d = NummerierungDialog(parent, "arabisch", (0, ""))     # if d.exec(): d.zahl(), d.kapitel() → (Überschriftsebene oder 0, Trennzeichen)
"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_ereignisse import nummerierung_verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_zustaende import kapitel as _kapitel, nummerierung_fuellen, nummerierung_nachziehen, zahl as _zahl


class NummerierungDialog(PanelFaehig, QDialog):
    """„Nummerierung der Beschriftung“: Schreibweise der Nummer und Kapitelnummer davor."""

    def __init__(self, parent=None, zahl: str = "arabisch", kapitel: tuple[int, str] = (0, "")):
        """Baut NummerierungDialog auf."""
        super().__init__(parent)
        self.daten = lade("beschriftung")["nummerierung"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, {})
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        fussleiste(self, v, ok_text=_t(self.daten["bestaetigen"]))
        nummerierung_fuellen(self, zahl, kapitel)
        nummerierung_verbinden(self)
        nummerierung_nachziehen(self)

    def zahl(self) -> str:
        """Gewähltes Zahlenformat."""
        return _zahl(self)

    def kapitel(self) -> tuple[int, str]:
        """(Überschriftsebene, Trennzeichen) der Kapitelnummer; Ebene 0 ohne Haken."""
        return _kapitel(self)
