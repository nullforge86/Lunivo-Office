"""Zahl-Zeile für Menüs: Symbol, Text und ein Zahlfeld, z. B. „Zusammenführen zu [Der 1 Abschnitt]“. Ein Klick auf die Zeile übergibt den Wert des
Feldes; Pfeile und Eingabe im Feld ändern nur den Wert. Gebaut aus ``MenueListe.zahl``, im Aufbau wie ``SchalterZeile``; Maße aus ``mass.py``."""
from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QSpinBox, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK, ABSTAND_MITTEL, DROPDOWN_ZEILE_PAD_V, ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe


class _Zahl(QSpinBox):
    """Zahlfeld, das beim Blättern einen ausgenommenen Wert überspringt (z. B. den eigenen Abschnitt)."""

    def __init__(self, ohne: int | None):
        """Baut das Feld auf; ``ohne``: übersprungener Wert oder ``None``."""
        super().__init__()
        self._ohne = ohne

    def stepBy(self, schritte: int) -> None:
        """Blättern; landet es auf dem ausgenommenen Wert, geht es einen weiter, am Rand bleibt der alte Wert."""
        alt = self.value()
        super().stepBy(schritte)
        if self.value() == self._ohne:
            super().stepBy(schritte)
            if self.value() == self._ohne:
                self.setValue(alt)


class ZahlZeile(QWidget):
    """Menüzeile mit Zahlfeld."""
    gewaehlt = Signal(int)

    def __init__(self, text: str, wert: int, von: int, bis: int, symbol: QIcon | None = None, muster: str = "{0}", ohne: int | None = None,
                 parent=None):
        """Baut die Zeile auf. ``muster``: Beschriftung des Werts mit ``{0}`` (Text davor und danach stehen im Feld)."""
        super().__init__(parent)
        h = _reihe("standard", self); h.setContentsMargins(ABSTAND_MITTEL, DROPDOWN_ZEILE_PAD_V, ABSTAND_MITTEL, DROPDOWN_ZEILE_PAD_V); h.setSpacing(ABSTAND_BLOCK)
        self.symbol = QLabel(); self.symbol.setFixedWidth(ICON_NORMAL)
        if symbol is not None:
            self.symbol.setPixmap(symbol.pixmap(ICON_NORMAL, ICON_NORMAL))
        h.addWidget(self.symbol)
        self.text = QLabel(text); h.addWidget(self.text, 1)
        vor, _platz, nach = muster.partition("{0}")
        self.feld = _Zahl(ohne)
        self.feld.setRange(von, bis); self.feld.setPrefix(vor); self.feld.setSuffix(nach); self.feld.setValue(wert)
        self.feld.setAccessibleName(text)
        h.addWidget(self.feld)
        self.setCursor(Qt.PointingHandCursor)

    def wert(self) -> int:
        """Der eingestellte Wert."""
        return self.feld.value()

    def mousePressEvent(self, e) -> None:
        """Ein Klick neben das Feld wählt den eingestellten Wert."""
        if e.button() == Qt.LeftButton and self.isEnabled():
            self.gewaehlt.emit(self.feld.value())
        else:
            super().mousePressEvent(e)
