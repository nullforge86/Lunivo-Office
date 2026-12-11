"""Der gestrichelte Rahmen über dem Kopf- bzw. Fußbereich des Blattes beim Bearbeiten.

Text, Schreibmarke, Markierung und die Felder der Zeile zeichnet der Kern auf das Blatt; Tasten und Maus gehen von der Dokumentansicht über
``writer.funktionen.ansicht`` (``kopffusstext_*``, ``objekttext_*``) an das Framework. Der Rahmen ist nur Bedienhilfe: durchsichtig, die Maus
geht hindurch."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QWidget

from writer.funktionen.kopffuss import blatttexte as T
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.strich import strichstift


class KopfFussFeld(QWidget):
    """Rahmen des Kopf- oder Fußbereichs (``zone``)."""

    def __init__(self, eltern: QWidget, zone: str):
        """Baut KopfFussFeld auf."""
        super().__init__(eltern)
        self.zone = zone
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setAccessibleName(T.ZONENNAMEN[zone])

    def paintEvent(self, _ev) -> None:
        """Zeichnet den gestrichelten Rahmen."""
        p = QPainter(self)
        p.setPen(strichstift())
        p.drawRect(self.rect().adjusted(0, 0, -1, -1))
