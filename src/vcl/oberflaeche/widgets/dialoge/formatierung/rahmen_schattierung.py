"""Teile des Dialogs Rahmen und Schattierung."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtWidgets import QDialog, QDoubleSpinBox, QLabel
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel


def _kopf(text: str) -> QLabel:
    """Kleine Überschrift über einem Feld — der Baustein ``abschnittstitel``."""
    return abschnittstitel(text)


class _AbstandDialog(QDialog):
    """„Optionen …“ am Seitenrand: Abstand des Rahmens vom Seitenrand."""
    def __init__(self, parent, mm: float):
        """Baut _AbstandDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Rahmen- und Schattierungsoptionen")
        v = _spalte("standard", self)
        g = FormularGitter(); v.addLayout(g)
        self.feld = QDoubleSpinBox(); self.feld.setRange(2, 30); self.feld.setSuffix(" mm"); self.feld.setValue(mm)
        g.zeile("Abstand vom Seitenrand", self.feld)
        fussleiste(self, v)

    def wert(self) -> float:
        """Eingegebener Abstand."""
        return self.feld.value()
