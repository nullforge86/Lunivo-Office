"""Rahmenseiten: welche Linien eines Rahmens gemeint sind, die Einträge des Rahmen-Menüs und das Sinnbild dazu."""
from __future__ import annotations

from enum import Flag, auto

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QIcon, QPainter, QPalette, QPen, QPixmap
from PySide6.QtWidgets import QApplication

import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class RahmenSeiten(Flag):
    """Seiten eines Rahmens als Flags."""
    KEINE = 0
    OBEN = auto()
    UNTEN = auto()
    LINKS = auto()
    RECHTS = auto()
    INNEN_H = auto()
    INNEN_V = auto()
    AUSSEN = OBEN | UNTEN | LINKS | RECHTS
    ALLE = AUSSEN | INNEN_H | INNEN_V


RAHMEN_EINTRAEGE = (
    ("unten", "Rahmenlinie unten", RahmenSeiten.UNTEN), ("oben", "Rahmenlinie oben", RahmenSeiten.OBEN),
    ("links", "Rahmenlinie links", RahmenSeiten.LINKS), ("rechts", "Rahmenlinie rechts", RahmenSeiten.RECHTS),
    None,
    ("kein", "Kein Rahmen", RahmenSeiten.KEINE), ("alle", "Alle Rahmenlinien", RahmenSeiten.ALLE),
    ("aussen", "Rahmenlinien außen", RahmenSeiten.AUSSEN), ("innen", "Rahmenlinie innen", RahmenSeiten.INNEN_H | RahmenSeiten.INNEN_V),
    ("innen_h", "Innere horizontale Rahmenlinie", RahmenSeiten.INNEN_H), ("innen_v", "Innere vertikale Rahmenlinie", RahmenSeiten.INNEN_V),
)


def rahmen_symbol(seiten: RahmenSeiten, groesse: int = 16) -> QIcon:
    """Kleines Quadrat, in dem nur die gemeinten Linien kräftig sind; folgt einem Farbwechsel von selbst."""
    return symbole.themen_symbol(lambda: _rahmen_bild(seiten, groesse), _rahmen_bild(seiten, groesse))


def _rahmen_bild(seiten: RahmenSeiten, groesse: int) -> QIcon:
    """Das Quadrat in den Farben der Palette, wie sie gerade ist."""
    pm = QPixmap(groesse, groesse); pm.fill(Qt.transparent)
    p = QPainter(pm)
    r = QRectF(1.5, 1.5, groesse - 3, groesse - 3)
    pal = QApplication.palette()                       # Farben der Oberfläche — im dunklen Design sonst kaum zu sehen
    blass = QPen(pal.color(QPalette.Mid), 1, Qt.DotLine)
    stark = QPen(pal.color(QPalette.WindowText), max(2.0, groesse / 8), Qt.SolidLine, Qt.RoundCap)
    mitte_x, mitte_y = r.center().x(), r.center().y()
    for flagge, linie in ((RahmenSeiten.OBEN, (r.left(), r.top(), r.right(), r.top())), (RahmenSeiten.UNTEN, (r.left(), r.bottom(), r.right(), r.bottom())),
                          (RahmenSeiten.LINKS, (r.left(), r.top(), r.left(), r.bottom())), (RahmenSeiten.RECHTS, (r.right(), r.top(), r.right(), r.bottom())),
                          (RahmenSeiten.INNEN_H, (r.left(), mitte_y, r.right(), mitte_y)), (RahmenSeiten.INNEN_V, (mitte_x, r.top(), mitte_x, r.bottom()))):
        p.setPen(stark if flagge in seiten else blass)
        p.drawLine(*[int(v) for v in linie])
    p.end()
    return QIcon(pm)
