"""Das schwebende Fenster der rechten Seitenleiste: Es nimmt Feld und Randleiste auf und gibt sie beim Schließen zurück."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QEvent, QObject, QTimer, Qt
from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe


class Schwebefenster(QWidget):
    """Fenster der gelösten Seitenleiste."""
    def __init__(self, eltern: QWidget, daten: dict, feld: QWidget, rand: QWidget, andocken: Callable[[], None]):
        """Baut Schwebefenster auf."""
        super().__init__(eltern, Qt.Tool)
        self.setWindowTitle(_t(daten["titel"]))
        self.setAttribute(Qt.WA_DeleteOnClose, False)
        self._andocken = andocken
        self._feld = feld
        sichtbar, hoehe = not feld.isHidden(), feld.height()
        lay = reihe("kein", self)
        lay.addWidget(feld)
        lay.addWidget(rand)
        feld.setVisible(sichtbar)
        rand.show()
        feld.installEventFilter(self)
        self.resize(self.sizeHint().width(), hoehe or self.sizeHint().height())

    def eventFilter(self, quelle: QObject, e: QEvent) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        if quelle is self._feld and e.type() in (QEvent.ShowToParent, QEvent.HideToParent):     # Feld zu oder auf: das Fenster folgt in der Breite
            QTimer.singleShot(0, self._breite_nachziehen)
        return False

    def _breite_nachziehen(self) -> None:
        """Breite an den Inhalt anpassen."""
        if self.layout() is not None:
            self.layout().activate()
            self.resize(self.sizeHint().width(), self.height())

    def closeEvent(self, e) -> None:
        """Räumt beim Schließen auf."""
        e.ignore()                                              # Schließen dockt wieder an: die Seitenleiste geht nie verloren
        self._andocken()

    def loslassen(self) -> None:
        """Vor dem Andocken: nicht mehr auf das Feld hören."""
        self._feld.removeEventFilter(self)
