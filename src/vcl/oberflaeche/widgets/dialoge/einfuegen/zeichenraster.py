"""Zeichenraster: aus dem früheren Modul „sonderzeichen“ herausgelöst."""
from __future__ import annotations
from PySide6.QtCore import QRect, QSize, Qt, Signal
from PySide6.QtGui import QFont, QPainter
from PySide6.QtWidgets import QApplication, QSizePolicy, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, RADIUS_KLEIN, SCHRIFT_SONDERZEICHEN_PX, SONDERZEICHEN_ZELLEN_SPALTEN
from vcl.oberflaeche.widgets.dialoge.einfuegen.sonderzeichen_hilfen import ZELLE


class Zeichenraster(QWidget):
    """Zeichen in Zellen, die sich der Breite anpassen: Spaltenzahl = Breite / Zelle, Höhe folgt der Zahl der Zeilen (``heightForWidth``)."""
    gewaehlt = Signal(int)
    gewaehlt_doppelt = Signal(int)

    def __init__(self, parent=None):
        """Baut Zeichenraster auf."""
        super().__init__(parent)
        self._zeichen: list[int] = []
        self._schrift = QFont(QApplication.font())
        self._aktuell = -1
        self.setFocusPolicy(Qt.StrongFocus)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.setMinimumWidth(0)

    def setze(self, zeichen: list[int], schrift: QFont | None = None) -> None:
        """Zeichen und Schrift setzen."""
        self._zeichen = list(zeichen)
        if schrift is not None:
            self._schrift = QFont(schrift); self._schrift.setPixelSize(SCHRIFT_SONDERZEICHEN_PX)
        self._aktuell = -1
        self.updateGeometry(); self.update()

    def zeichen(self) -> list[int]:
        """Angezeigte Zeichen."""
        return self._zeichen

    def waehle(self, code: int | None) -> None:
        """Zeichen auswählen."""
        self._aktuell = self._zeichen.index(code) if code in self._zeichen else -1
        self.update()

    def spalten(self) -> int:
        """Spaltenzahl bei der Breite."""
        return max(1, self.width() // ZELLE)

    def hasHeightForWidth(self) -> bool:
        """Die Höhe hängt von der Breite ab."""
        return True

    def heightForWidth(self, breite: int) -> int:
        """Höhe, die bei dieser Breite benötigt wird."""
        sp = max(1, breite // ZELLE)
        return max(1, -(-len(self._zeichen) // sp)) * ZELLE + 1

    def sizeHint(self) -> QSize:
        """Bevorzugte Größe."""
        return QSize(ZELLE * SONDERZEICHEN_ZELLEN_SPALTEN + 1, self.heightForWidth(ZELLE * SONDERZEICHEN_ZELLEN_SPALTEN))

    def minimumSizeHint(self) -> QSize:
        """Kleinste sinnvolle Größe."""
        return QSize(ZELLE, ZELLE + 1)

    def zelle_von(self, i: int) -> QRect:
        """Rechteck der Zelle."""
        sp = self.spalten()
        return QRect((i % sp) * ZELLE, (i // sp) * ZELLE, ZELLE, ZELLE)

    def paintEvent(self, _ev) -> None:
        """Zeichnet das Widget wie die Vorlage: Zeichen ohne Zellränder, das gewählte auf einem abgerundeten Feld."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        pal = self.palette()
        p.fillRect(self.rect(), pal.base())
        p.setFont(self._schrift)
        for i, cp in enumerate(self._zeichen):
            r = self.zelle_von(i)
            if i == self._aktuell:
                p.setPen(Qt.NoPen); p.setBrush(pal.highlight() if self.hasFocus() else pal.midlight())
                p.drawRoundedRect(r.adjusted(ABSTAND_ENG, ABSTAND_ENG, -ABSTAND_ENG, -ABSTAND_ENG), RADIUS_KLEIN, RADIUS_KLEIN)
            p.setPen(pal.highlightedText().color() if i == self._aktuell and self.hasFocus() else pal.text().color())
            p.drawText(r, Qt.AlignCenter, chr(cp))
        p.end()

    def _index_bei(self, pos) -> int:
        """Index des Zeichens an der Position."""
        i = (pos.y() // ZELLE) * self.spalten() + pos.x() // ZELLE
        return i if 0 <= i < len(self._zeichen) and pos.x() < self.spalten() * ZELLE else -1

    def mousePressEvent(self, ev) -> None:
        """Reagiert auf das Drücken einer Maustaste."""
        i = self._index_bei(ev.position().toPoint())
        if i >= 0:
            self._setze_index(i)
        self.setFocus(Qt.MouseFocusReason)

    def mouseDoubleClickEvent(self, ev) -> None:
        """Reagiert auf einen Doppelklick."""
        i = self._index_bei(ev.position().toPoint())
        if i >= 0:
            self.gewaehlt_doppelt.emit(self._zeichen[i])

    def _setze_index(self, i: int) -> None:
        """Auswahl setzen."""
        self._aktuell = i
        self.update()
        self.gewaehlt.emit(self._zeichen[i])

    def keyPressEvent(self, ev) -> None:
        """Reagiert auf Tastendrücke."""
        sp = self.spalten()
        schritt = {Qt.Key_Left: -1, Qt.Key_Right: 1, Qt.Key_Up: -sp, Qt.Key_Down: sp}.get(ev.key())
        if schritt is None or not self._zeichen:
            return super().keyPressEvent(ev)
        i = min(len(self._zeichen) - 1, max(0, (self._aktuell if self._aktuell >= 0 else 0) + (schritt if self._aktuell >= 0 else 0)))
        self._setze_index(i)

    def focusInEvent(self, ev) -> None:
        """Reagiert auf den Erhalt des Fokus."""
        super().focusInEvent(ev); self.update()

    def focusOutEvent(self, ev) -> None:
        """Reagiert auf den Verlust des Fokus."""
        super().focusOutEvent(ev); self.update()
