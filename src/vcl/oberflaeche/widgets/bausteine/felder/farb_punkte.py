"""Farbpunkte unter einer Stilauswahl: ein runder Knopf je Farbe oder Farbreihe, höchstens einer gewählt; die Wahl färbt die Vorschauen darüber um.

    p = FarbPunkte([("Blau", ["#4a8fd8"]), ("Farbig 1", ["#4a8fd8", "#f08c00", "#868e96"])], an=0, spalten=6)
    p.gewaehlt.connect(lambda nummer: ...)

Eine Reihe aus mehreren Farben zeigt ihr Punkt in Streifen nebeneinander.
"""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import QLabel, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, ICON_NORMAL, SCHRIFT_GRUPPENTITEL_PX
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.symbole import raster_symbol
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter, spalte


def _punkt(farben: list[str]):
    """Zeichner eines Punktes: eine Farbe füllt ihn, mehrere stehen als Streifen nebeneinander (geglätteter Rand statt Beschneidung)."""
    def zeichne(p: QPainter, r: QRectF) -> None:
        rund = QPainterPath(); rund.addEllipse(r)
        breite = r.width() / len(farben)
        for i, f in enumerate(farben):
            streifen = QPainterPath(); streifen.addRect(QRectF(r.left() + i * breite, r.top(), breite, r.height()))
            p.fillPath(rund.intersected(streifen), QColor(f))
    return zeichne


class FarbPunkte(QWidget):
    """Farbpunkte in ``spalten`` Spalten (ohne Angabe alle in einer Reihe), darüber die Überschrift ``titel``; ``an``: die Nummer des gewählten
    Punktes oder ``None``."""
    gewaehlt = Signal(int)

    def __init__(self, farben: list[tuple[str, list[str]]], an: int | None = None, spalten: int | None = None, titel: str = "", parent=None):
        """Baut FarbPunkte auf."""
        super().__init__(parent)
        v = spalte("eng", self)
        if titel:
            t = QLabel(titel); hinweis_stil(t, zusatz="font-size: " f"{SCHRIFT_GRUPPENTITEL_PX}" "px;")
            v.addWidget(t)
        self.knoepfe: list[QToolButton] = []
        groesse = QSize(ICON_NORMAL, ICON_NORMAL)
        for i, (name, reihe) in enumerate(farben):
            k = werkzeugknopf("standard", symbolbild=raster_symbol(_punkt(list(reihe)), groesse), bildgroesse=groesse, tooltip=name, name=name,
                              umschaltbar=True, an=i == an, aktion=lambda i=i: self.gewaehlt.emit(i))
            k.setAutoExclusive(True)
            self.knoepfe.append(k)
        v.addLayout(kachel_gitter(self.knoepfe, spalten or len(farben), abstand=ABSTAND_KLEIN, rest_dehnt=True, oben_links=True))

    def setze(self, an: int | None) -> None:
        """Den Punkt ``an`` wählen, ohne ``gewaehlt`` zu melden; ``None``: keinen (z. B. beim Öffnen nach dem Stand des Objekts)."""
        for i, k in enumerate(self.knoepfe):
            k.setAutoExclusive(False); k.setChecked(i == an); k.setAutoExclusive(True)
