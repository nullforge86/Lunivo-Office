"""Die Bildchen für die Position einer Initiale (wie in der Vorlage): Textzeilen in Grau, der Anfangsbuchstabe als blaues „T“;
bei „Ohne“ ist das „T“ kleiner; oben schließt es immer mit der ersten Textzeile ab.

    f = initiale_zeichner("text")        # f(QPainter, QRectF) zeichnet das Bildchen in das Rechteck; Arten: ohne, text, rand
"""
from __future__ import annotations

from typing import Callable

from PySide6.QtCore import QLineF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen, QTransform

from vcl.oberflaeche.widgets.bausteine.abstaende import ANTEIL_STIFT_UMBRUCHZEILE, STIFT_UMBRUCHZEILE_MIN
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, UMBRUCH_LINIE

ZEILEN = 6              # Textzeilen im Bildchen
INITIAL_ZEILEN = 3      # so viele Zeilen hoch ist die Initiale
OHNE_ZEILEN = 2         # so viele Zeilen hoch ist das gewöhnliche „T“ bei „Ohne“
RAND = 0.08             # Seitenrand links und rechts, Anteil der Breite


def _buchstabe(p: QPainter, links: float, oben: float, hoehe: float, farbe: QColor) -> float:
    """Ein fettes „T“ mit der Oberkante ``oben`` und der Höhe ``hoehe`` zeichnen; gibt seine Breite zurück."""
    f = QFont(p.font()); f.setBold(True)
    pfad = QPainterPath(); pfad.addText(0, 0, f, "T")
    b = pfad.boundingRect()
    mass = hoehe / b.height()
    t = QTransform(); t.translate(links, oben); t.scale(mass, mass); t.translate(-b.left(), -b.top())
    p.fillPath(t.map(pfad), farbe)
    return b.width() * mass


def initiale_zeichner(art: str) -> Callable[[QPainter, QRectF], None]:
    """Zeichenfunktion für eine Position der Initiale."""
    def zeichne(p: QPainter, r: QRectF) -> None:
        """Bildchen der Initiale zeichnen."""
        p.save()
        z_h = r.height() / (ZEILEN * 2 - 1)                          # Zeilenhöhe = Lücke
        links, rechts = r.left() + r.width() * RAND, r.right() - r.width() * RAND
        p.setPen(QPen(QColor(*UMBRUCH_LINIE), max(STIFT_UMBRUCHZEILE_MIN, z_h * ANTEIL_STIFT_UMBRUCHZEILE), Qt.SolidLine, Qt.RoundCap))

        def zeile(i: int, von: float) -> None:
            """Eine Textzeile im Bildchen zeichnen."""
            y = r.top() + z_h * (2 * i) + z_h / 2
            p.drawLine(QLineF(von, y, rechts, y))

        hoch = OHNE_ZEILEN if art == "ohne" else INITIAL_ZEILEN
        x = r.left() if art == "rand" else links
        breite = _buchstabe(p, x, r.top(), z_h * (hoch * 2 - 1), QColor(Farbe.BLAU))      # oben bündig mit der ersten Textzeile
        for i in range(ZEILEN):
            zeile(i, x + breite + z_h if art == "rand" or i < hoch else links)
        p.restore()
    return zeichne
