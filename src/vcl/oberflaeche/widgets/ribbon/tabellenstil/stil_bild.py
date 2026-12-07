"""Bilder für den Reiter „Tabellenstil“: Beispieltabelle eines Stils und runder Farbknopf. Nur Darstellung; was zu zeichnen ist, kommt als Vorschau."""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap

from writer.werkzeugleisten.tabellenstil import vorschau
from vcl.oberflaeche.rendering.formen.flaechen import Linie
from vcl.oberflaeche.widgets.bausteine.abstaende import (ANTEIL_TABELLENSTIL_STRICH, BILDPUNKTE_JE_PUNKT, RAND_TABELLENSTIL_BILD, RAND_THEMENFARBE,
    STIFT_BILDCHEN, ZELLEN_TABELLENSTIL_VORSCHAU)
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


def stil_bild(vorlage: str, optionen: int, groesse: tuple[int, int]) -> QPixmap:
    """Beispieltabelle mit Füllungen, Linien und je Zelle einem Strich als Text."""
    pm = QPixmap(QSize(*groesse))
    pm.fill(QColor(Farbe.WEISS))
    p = QPainter(pm)
    n, rand = ZELLEN_TABELLENSTIL_VORSCHAU, RAND_TABELLENSTIL_BILD
    breite, hoehe = (groesse[0] - 2 * rand) / n, (groesse[1] - 2 * rand) / n
    zellen = vorschau(vorlage, optionen, n, n)
    for z in zellen:
        r = QRectF(rand + z.spalte * breite, rand + z.zeile * hoehe, breite, hoehe)
        if z.hintergrund:
            p.fillRect(r, QColor(z.hintergrund))
        p.setPen(QPen(QColor(z.schriftfarbe or Farbe.SCHWARZ), STIFT_BILDCHEN))
        einzug = r.width() * ANTEIL_TABELLENSTIL_STRICH
        p.drawLine(QPointF(r.left() + einzug, r.center().y()), QPointF(r.right() - einzug, r.center().y()))
    for z in zellen:                                    # Linien über alle Füllungen
        x, y = rand + z.spalte * breite, rand + z.zeile * hoehe
        for g in z.linien:
            Linie(g.farbe, g.breite_pt, g.art).zeichne(p, x + g.x1 * breite, y + g.y1 * hoehe, x + g.x2 * breite, y + g.y2 * hoehe, BILDPUNKTE_JE_PUNKT)
    p.end()
    return pm


def stil_symbol(vorlage: str, optionen: int, groesse: tuple[int, int]) -> QIcon:
    """Stilvorschau als Symbol."""
    return QIcon(stil_bild(vorlage, optionen, groesse))


def farbkreis(farbe: str, gewaehlt: bool, groesse: tuple[int, int]) -> QIcon:
    """Farbkreis der Themenfarbe."""
    pm = QPixmap(QSize(*groesse))
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    r = QRectF(0, 0, *groesse).adjusted(RAND_THEMENFARBE, RAND_THEMENFARBE, -RAND_THEMENFARBE, -RAND_THEMENFARBE)
    p.setPen(Qt.NoPen)
    p.setBrush(QColor(farbe))
    p.drawEllipse(r)
    if gewaehlt:
        symbole.in_rechteck(p, "check", r, Farbe.WEISS)
    p.end()
    return QIcon(pm)
