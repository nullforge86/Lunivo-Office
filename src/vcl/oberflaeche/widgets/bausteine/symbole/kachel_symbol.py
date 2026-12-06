"""Das Symbol einer Kachel: aus einem Bild oder einer Zeichenfunktion wird ein ``QIcon``."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap


def raster_symbol(bild, groesse: QSize, blass: bool = False) -> QIcon:
    """Aus QIcon, QPixmap oder einer Zeichenfunktion ``f(QPainter, QRectF)`` ein Symbol machen; ``blass``: für Graues (nicht möglich)."""
    if bild is None:
        return QIcon()
    if isinstance(bild, QIcon):
        return bild
    if isinstance(bild, QPixmap):
        return QIcon(bild)
    pm = QPixmap(groesse); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    if blass:
        p.setOpacity(0.4)
    bild(p, QRectF(0, 0, groesse.width(), groesse.height()))
    p.end()
    return QIcon(pm)
