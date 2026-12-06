"""Freiform: der Umriss einer Form aus ihren Punkten als Qt-Pfad (nur die Geometrie für das Vorschaubild der Form).

Die Punkte (``daten["punkte"]``, Elemente ``[typ, x, y]``), ihre Rechnung und das Zeichnen im Dokument gehören dem Kern (``core/geometrie/freiform.py``); die Oberfläche
holt die Pfadanweisungen über ``writer.anbindung`` (``freiform_ops``)."""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF
from PySide6.QtGui import QPainterPath

from writer.anbindung import freiform_ops


def pfad(punkte: list, r: QRectF) -> QPainterPath:
    """Der Pfad der Punktliste im Rechteck ``r``."""
    p = QPainterPath()
    for art, *werte in freiform_ops(punkte, r.x(), r.y(), r.width(), r.height()):
        it = iter(werte)
        pkt = list(map(QPointF, it, it))
        if art == "M":
            p.moveTo(*pkt)
        elif art == "L":
            p.lineTo(*pkt)
        elif art == "C":
            p.cubicTo(*pkt)
        elif art == "Z":
            p.closeSubpath()
    return p
