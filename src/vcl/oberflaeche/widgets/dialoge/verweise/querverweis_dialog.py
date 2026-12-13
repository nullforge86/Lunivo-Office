"""Fenster „Querverweis“: Verweistyp, Verweisen auf, „Als Hyperlink einfügen“, „Oben/unten einschließen“ und die Liste „Für welche …“. „Einfügen“
meldet ``einfuegen(ziel, wie, link, oben_unten)`` und lässt das Fenster offen; „Abbrechen“ wird danach zu „Schließen“. Hier wird nur zusammengesetzt:
Daten (``querverweis.json``), Aktionen, Teile und Raster (``beschriftung_aufbau``), Knopfzeile, Ereignisse und Zustand.

    d = QuerverweisDialog(parent, ziele)        # d.einfuegen(ziel, wie, link, oben_unten)"""
from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_ereignisse import verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.querverweis_zustaende import art_gewaehlt, ergebnis, fuellen


class QuerverweisDialog(PanelFaehig, QDialog):
    """Querverweis auf ein Ziel aus ``querverweis_ziele``."""
    einfuegen = Signal(object, str, bool, bool)          # (Ziel aus ``querverweis_ziele``, wie, als Hyperlink, oben/unten)

    def __init__(self, parent=None, ziele=None):
        """Baut QuerverweisDialog auf."""
        super().__init__(parent)
        self.daten = lade("querverweis")["querverweis"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.ziele = list(ziele or [])
        v = spalte("standard", self)
        tun = aktionen(self)
        self.teile = teile(self.daten, tun)
        v.addLayout(formular(self.daten["aufbau"], self.teile), 1)
        self.zeile = knopfzeile(self, ok_text=_t(self.daten["ok"]), bei_ok=tun["melden"])
        v.addWidget(self.zeile)
        fuellen(self)
        verbinden(self)
        art_gewaehlt(self)

    def ergebnis(self):
        """Ziel und Art des Verweises."""
        return ergebnis(self)
