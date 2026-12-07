"""Die Ereignisse des Andockens: der Griff (anklicken oder ziehen) und der Klick ins Dokument bei gelöster Nadel."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, QPoint, QTimer, Qt
from PySide6.QtWidgets import QApplication, QWidget

from .aktionen import losgelassen, versetzen, zuklappen


class Griffzug(QObject):
    """Ziehen am Griff der Leiste."""
    def __init__(self, a):
        """Baut Griffzug auf."""
        super().__init__(a)
        self.a = a
        self._druck: QPoint | None = None
        self._gezogen = False

    def eventFilter(self, quelle: QObject, e: QEvent) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        art = e.type()
        if art == QEvent.MouseButtonPress and e.button() == Qt.LeftButton:
            self._druck, self._gezogen = e.globalPosition().toPoint(), False
        elif art == QEvent.MouseMove and self._druck is not None:
            wo = e.globalPosition().toPoint()
            if self._gezogen or (wo - self._druck).manhattanLength() >= QApplication.startDragDistance():
                self._gezogen = True
                if self.a.schwebt:
                    versetzen(self.a, wo)
        elif art == QEvent.MouseButtonRelease and self._druck is not None:
            wo, self._druck = e.globalPosition().toPoint(), None
            QTimer.singleShot(0, lambda: losgelassen(self.a, wo, self._gezogen))     # erst nach dem Ereignis: der Griff wechselt dabei das Fenster
        return False


class Aussenklick(QObject):
    """Klappt die Leiste bei Klick ins Dokument zu."""
    def __init__(self, a):
        """Baut Aussenklick auf."""
        super().__init__(a)
        self.a = a

    def eventFilter(self, quelle: QObject, e: QEvent) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        a = self.a
        if e.type() == QEvent.MouseButtonPress and not a.angeheftet and not a.schwebt and self._im_dokument(quelle) and not a.feld.isHidden():
            QTimer.singleShot(0, lambda: zuklappen(a))
        return False

    def _im_dokument(self, w: QObject) -> bool:
        """Wahr, wenn das Widget zum Dokument gehört."""
        return isinstance(w, QWidget) and self.a.fenster.docs.stack.isAncestorOf(w)
