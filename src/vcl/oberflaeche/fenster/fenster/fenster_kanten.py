"""Fensterkanten: Größenzeiger und Größe ziehen (anwendungsweit, weil Kinderwidgets die Kanten bedecken)."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtWidgets import QApplication, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_FENSTERKANTE


class KantenFilter(QObject):
    """Erlaubt das Ziehen der Größe am Rand des rahmenlosen Fensters."""
    def __init__(self, fenster: QWidget):
        """Baut KantenFilter auf."""
        super().__init__(fenster)
        self.fenster = fenster
        self._zeiger = False

    def _kanten(self, global_pos) -> Qt.Edges:
        """Kanten des Fensters unter der Mausposition."""
        f = self.fenster
        if f.isMaximized() or f.isFullScreen() or not f.isVisible():
            return Qt.Edges()
        pos = f.mapFromGlobal(global_pos.toPoint())
        k = Qt.Edges()
        if pos.x() < BREITE_FENSTERKANTE:
            k |= Qt.LeftEdge
        elif pos.x() >= f.width() - BREITE_FENSTERKANTE:
            k |= Qt.RightEdge
        if pos.y() < BREITE_FENSTERKANTE:
            k |= Qt.TopEdge
        elif pos.y() >= f.height() - BREITE_FENSTERKANTE:
            k |= Qt.BottomEdge
        return k

    @staticmethod
    def _zeigerform(k: Qt.Edges):
        """Mauszeiger passend zu den Kanten setzen."""
        waag, senk = bool(k & (Qt.LeftEdge | Qt.RightEdge)), bool(k & (Qt.TopEdge | Qt.BottomEdge))
        if waag and senk:
            gleich = bool(k & Qt.LeftEdge) == bool(k & Qt.TopEdge)
            if gleich:
                return Qt.SizeFDiagCursor
            return Qt.SizeBDiagCursor
        if waag:
            return Qt.SizeHorCursor
        return Qt.SizeVerCursor

    def _zeiger_ende(self) -> None:
        """Mauszeiger zurücksetzen."""
        if self._zeiger:
            QApplication.restoreOverrideCursor()
            self._zeiger = False

    def eventFilter(self, obj, ev):
        """Fängt Ereignisse der überwachten Objekte ab."""
        t = ev.type()
        if t not in (QEvent.MouseMove, QEvent.MouseButtonPress) or not isinstance(obj, QWidget) or obj.window() is not self.fenster:
            return False
        k = self._kanten(ev.globalPosition())
        if not k:
            self._zeiger_ende()
            return False
        if t == QEvent.MouseMove:
            if not self._zeiger:
                QApplication.setOverrideCursor(self._zeigerform(k))
                self._zeiger = True
            else:
                QApplication.changeOverrideCursor(self._zeigerform(k))
            return False
        if ev.button() == Qt.LeftButton and self.fenster.windowHandle():
            self._zeiger_ende()
            self.fenster.windowHandle().startSystemResize(k)
            return True
        return False
