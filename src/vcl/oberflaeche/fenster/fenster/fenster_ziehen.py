"""Reiterleiste als Titelzeile: ziehen auf leerer Fläche verschiebt das Fenster, Doppelklick maximiert."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.fenster.fenster.fensterpunkte_aktionen import umschalten_maximiert


class ZiehFilter(QObject):
    """``griff`` ist die Leiste; ``quelle`` das Widget, auf dem der Filter liegt (die Leiste selbst oder die Reiterleiste darin)."""

    def __init__(self, fenster: QWidget, griff: QWidget, quelle: QWidget):
        """Baut ZiehFilter auf."""
        super().__init__(fenster)
        self.fenster, self.griff, self.quelle = fenster, griff, quelle

    def _leer(self, pos) -> bool:
        """Wahr, wenn an der Position kein Bedienelement liegt."""
        if self.quelle is self.griff:
            kind = self.griff.childAt(pos.toPoint())
            return kind is None or kind is self.griff
        return self.quelle.tabAt(pos.toPoint()) < 0

    def eventFilter(self, obj, ev):
        """Fängt Ereignisse der überwachten Objekte ab."""
        t = ev.type()
        if t not in (QEvent.MouseButtonPress, QEvent.MouseButtonDblClick) or ev.button() != Qt.LeftButton or not self._leer(ev.position()):
            return False
        if t == QEvent.MouseButtonDblClick:
            umschalten_maximiert(self.fenster)
        elif self.fenster.windowHandle():
            self.fenster.windowHandle().startSystemMove()
        return True
