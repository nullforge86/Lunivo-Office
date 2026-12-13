"""Das Symbol einer Kachel: aus einem Bild oder einer Zeichenfunktion wird ein ``QIcon``."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap

from vcl.oberflaeche.widgets.bausteine.abstaende import SYMBOL_RASTERFAKTOR


_GERASTERT: dict[tuple, QIcon] = {}                   # Zeichenfunktionen mit ``schluessel``: einmal gerastert, bei jedem Neubau des Bandes wieder verwendet


def raster_symbol(bild, groesse: QSize, blass: bool = False) -> QIcon:
    """Aus QIcon, QPixmap oder einer Zeichenfunktion ``f(QPainter, QRectF)`` ein Symbol machen; ``blass``: für Graues (nicht möglich).
    Eine Zeichenfunktion wird in ``SYMBOL_RASTERFAKTOR``-facher Auflösung gerastert, damit das Symbol bei Bildschirmskalierung scharf bleibt.
    Trägt sie ein Attribut ``schluessel``, hängt ihr Bild nur davon ab (nicht vom Thema): es wird dann nur einmal gerastert."""
    if bild is None:
        return QIcon()
    if isinstance(bild, QIcon):
        return bild
    if isinstance(bild, QPixmap):
        return QIcon(bild)
    schluessel = getattr(bild, "schluessel", None)
    if schluessel is not None:
        schluessel = (schluessel, groesse.width(), groesse.height(), blass)
        if schluessel in _GERASTERT:
            return _GERASTERT[schluessel]
    pm = QPixmap(groesse * SYMBOL_RASTERFAKTOR); pm.setDevicePixelRatio(SYMBOL_RASTERFAKTOR); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    if blass:
        p.setOpacity(0.4)
    bild(p, QRectF(0, 0, groesse.width(), groesse.height()))
    p.end()
    symbol = QIcon(pm)
    if schluessel is not None:
        _GERASTERT[schluessel] = symbol
    return symbol
