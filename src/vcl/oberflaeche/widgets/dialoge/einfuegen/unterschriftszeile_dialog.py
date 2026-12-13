"""Fenster „Unterschriftszeile“: Name und Funktion des Unterzeichners, darunter die Zeile so, wie das Dokument sie zeigt, und ein Hinweis, wie
unterschrieben wird. Aufbau und Texte aus ``unterschrift.json`` (Abschnitt ``zeile``), gebaut mit dem Datenaufbau der Fenster.

    d = UnterschriftszeileDialog(parent)          # if d.exec(): name, funktion = d.ergebnis(); d.farbe()

Das Fenster ändert das Dokument nicht selbst."""
from __future__ import annotations

from PySide6.QtCore import QRect
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_VORSCHAU_KLEIN
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise import formular_aus_daten, teile_aus_fensterdaten
from vcl.oberflaeche.widgets.menues.vorschaubilder import unterschrift_zeichner
import writer.funktionen.objekte as FW


class UnterschriftszeileDialog(PanelFaehig, QDialog):
    """Platzhalter für eine Unterschrift einrichten."""
    def __init__(self, parent=None):
        """Baut das Fenster aus den Daten."""
        super().__init__(parent)
        self.daten = lade("unterschrift")["zeile"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile_aus_fensterdaten(self.daten, {})
        self.teile["vorschau"] = VorschauFlaeche(self._vorschau, HOEHE_VORSCHAU_KLEIN)
        self.teile["hinweis"] = text_label(_t(self.daten["hinweis"]))
        v.addLayout(formular_aus_daten(self.daten["aufbau"], self.teile))
        v.addStretch(1)
        fussleiste(self, v, ok_text=_t(self.daten["bestaetigen"]))
        for n in ("name", "funktion"):
            self.teile[n].textChanged.connect(lambda _text: self.teile["vorschau"].update())

    def _vorschau(self, p: QPainter, r: QRect) -> None:
        """Die Zeile mit den eingegebenen Angaben, wie der Kern sie zeichnet."""
        unterschrift_zeichner(FW.unterschriftszeile(*self.ergebnis(), self.farbe()), papier=False)(p, r)

    def ergebnis(self) -> tuple[str, str]:
        """Name und Funktion des Unterzeichners."""
        return self.teile["name"].text().strip(), self.teile["funktion"].text().strip()

    def farbe(self) -> str:
        """Farbe der Zeile."""
        return self.daten["farbe"]
