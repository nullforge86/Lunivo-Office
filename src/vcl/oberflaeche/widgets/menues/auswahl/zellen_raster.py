"""Zellenraster: wie in der Vorlage die Tabelle einfügen — mit der Maus über Zellen fahren, „3 × 4“ lesen, klicken."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QPainter, QPen
from PySide6.QtWidgets import QLabel, QMenu, QWidget, QWidgetAction
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, DROPDOWN_RASTERZELLE, RAND_ZELLENRASTER
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class _Gitter(QWidget):
    """Zellengitter zur Wahl der Tabellengröße."""
    def __init__(self, raster: "ZellenRaster", zeilen: int, spalten: int, zelle: int = DROPDOWN_RASTERZELLE):
        """Baut _Gitter auf."""
        super().__init__()
        self._r, self.zeilen, self.spalten, self.zelle = raster, zeilen, spalten, zelle
        self.an = (0, 0)                                  # (Zeilen, Spalten) unter der Maus; (0, 0) = keine
        self.setMouseTracking(True)
        self.setFixedSize(spalten * zelle + 1, zeilen * zelle + 1)

    def _zelle_bei(self, pos) -> tuple[int, int]:
        """Zeile und Spalte an der Position."""
        s, z = int(pos.x() // self.zelle) + 1, int(pos.y() // self.zelle) + 1
        return (z, s) if 1 <= z <= self.zeilen and 1 <= s <= self.spalten else (0, 0)

    def setze(self, z: int, s: int) -> None:
        """Markierte Größe setzen."""
        self.an = (z, s)
        self._r._beschriften(z, s)
        self.update()

    def mouseMoveEvent(self, e):
        """Reagiert auf Mausbewegungen."""
        self.setze(*self._zelle_bei(e.position()))

    def leaveEvent(self, e):
        """Reagiert, wenn die Maus das Widget verlässt."""
        self.setze(0, 0)

    def mouseReleaseEvent(self, e):
        """Reagiert auf das Loslassen einer Maustaste."""
        z, s = self._zelle_bei(e.position())
        if z:
            self._r.waehle(z, s)

    def paintEvent(self, e):
        """Zeichnet das Widget."""
        p = QPainter(self)
        pal = self.palette()
        for z in range(self.zeilen):
            for s in range(self.spalten):
                r = QRectF(s * self.zelle + 1, z * self.zelle + 1, self.zelle - 2, self.zelle - 2)
                an = z < self.an[0] and s < self.an[1]
                p.setPen(QPen(pal.highlight().color() if an else pal.windowText().color(), 1))   # dunkle Ränder wie die Vorlage
                p.setBrush(pal.highlight().color().lighter(170) if an else pal.base())
                p.drawRect(r)


class ZellenRaster(MenueListe):
    """Meldet ``gewaehlt(zeilen, spalten)``. Darunter lassen sich mit ``fuss(...)`` weitere Einträge anhängen."""

    gewaehlt = Signal(int, int)

    def __init__(self, parent=None, zeilen: int = 8, spalten: int = 10, *, leer_text: str = "Tabelle einfügen"):
        """Baut ZellenRaster auf."""
        super().__init__(parent)
        self._leer = leer_text
        wid = QWidget()
        v = _spalte("panel", wid)
        self.beschriftung = QLabel(leer_text)
        self.gitter = _Gitter(self, zeilen, spalten)
        v.addWidget(self.beschriftung); v.addWidget(self.gitter)
        self.widget(wid)

    def _beschriften(self, z: int, s: int) -> None:
        """Größe als Text anzeigen."""
        self.beschriftung.setText(f"{z} × {s} Tabelle" if z else self._leer)

    def waehle(self, zeilen: int, spalten: int) -> None:
        """Größe melden und schließen."""
        self.gewaehlt.emit(zeilen, spalten)
        self.close()

    def fuss(self, text: str, aktion) -> None:
        """Menüeintrag unter dem Gitter."""
        self.addSeparator()
        self.eintrag(text, aktion)
