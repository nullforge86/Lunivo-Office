"""Fenster „Seite einrichten“ mit den Reitern Seitenränder, Papier, Layout und Spalten. Hier wird nur zusammengesetzt: Daten
(``seite_einrichten.json``), Aktionen, Teile (Raster der Druckeinstellungen) und Reiter (``seite_einrichten_aufbau``), Ereignisse und Zustand.

    d = SeiteEinrichtenDialog(seite, parent)     # if d.exec(): editor.seiteneinrichtung_geaendert(d.ergebnis())

``seite`` bleibt unverändert; ``ergebnis()`` ist eine Kopie mit der Wahl des Fensters."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_aktionen import aktionen, annehmen
from vcl.oberflaeche.widgets.dialoge.dokument import teile
from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_aufbau import reiter
from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_ereignisse import seite_einrichten_verbinden
from vcl.oberflaeche.widgets.dialoge.seite.seite_einrichten_zustaende import ergebnis, fuellen


class SeiteEinrichtenDialog(PanelFaehig, QDialog):
    """Dialog „Seite einrichten“."""
    def __init__(self, seite, parent=None):
        """Baut SeiteEinrichtenDialog auf."""
        super().__init__(parent)
        self.daten = lade("seite_einrichten")["seite_einrichten"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.seite = seite.copy()
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        self.reiter = reiter(self.daten["reiter"], self.teile)
        v.addWidget(self.reiter); v.addStretch(1)
        fussleiste(self, v)
        fuellen(self)
        seite_einrichten_verbinden(self)

    def ergebnis(self):
        """Die Seite mit der Wahl des Fensters."""
        return ergebnis(self)

    def accept(self) -> None:
        """Nur übernehmen, wenn die Ränder Platz für Text lassen."""
        if annehmen(self):
            super().accept()
