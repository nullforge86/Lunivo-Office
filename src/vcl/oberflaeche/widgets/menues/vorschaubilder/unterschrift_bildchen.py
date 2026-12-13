"""Bildchen einer Unterschrift (Einfügen ▸ Unterschrift): gezeichnet oder getippt so, wie der Kern sie ins Dokument zeichnet, ein Bild so, wie es ist.
Die Unterschrift steht mittig und so groß, wie sie in das Rechteck passt."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QRectF
from PySide6.QtGui import QColor, QImage, QPainter

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import writer.funktionen.objekte as FW

Zeichner = Callable[[QPainter, QRectF], None]


def eingepasst(r: QRectF, breite: float, hoehe: float) -> QRectF:
    """Das größte Rechteck mit dem Seitenverhältnis ``breite`` : ``hoehe``, das mittig in ``r`` passt."""
    f = min(r.width() / max(breite, 1), r.height() / max(hoehe, 1))
    return QRectF(r.x() + (r.width() - breite * f) / 2, r.y() + (r.height() - hoehe * f) / 2, breite * f, hoehe * f)


def bild_zeichnen(p: QPainter, r: QRectF, bild: QImage) -> None:
    """Ein Bild mittig und eingepasst in ``r`` zeichnen."""
    p.save()
    p.setRenderHint(QPainter.SmoothPixmapTransform)
    p.drawImage(eingepasst(QRectF(r), bild.width(), bild.height()), bild)
    p.restore()


def _massstab(p: QPainter) -> float:
    """Bildpunkte des Geräts je Bildpunkt des Zeichners (Bildschirmskalierung und Vergrößerung)."""
    geraet = p.device().devicePixelRatioF() if p.device() is not None else 1
    return abs(p.worldTransform().m11()) * geraet or 1


def unterschrift_zeichner(u: FW.GespeicherteUnterschrift, papier: bool = True) -> Zeichner:
    """Zeichenfunktion einer Unterschrift; ``papier``: auf weißem Grund (Kacheln der Klappe, auch im dunklen Thema lesbar)."""
    bild = None if u.art == FW.UNTERSCHRIFT_FORM else QImage.fromData(u.png)

    def f(p: QPainter, r: QRectF) -> None:
        """Unterschrift zeichnen."""
        r = QRectF(r)
        if papier:
            p.fillRect(r, QColor(Farbe.PAPIER))
        if bild is not None:
            bild_zeichnen(p, r, bild)
            return
        ziel = eingepasst(r, u.breite, u.hoehe)
        b, h, roh = FW.unterschrift_vorschau(u, ziel.width() / max(u.breite, 1) * _massstab(p))
        p.drawImage(ziel, QImage(roh, b, h, QImage.Format_RGBA8888).copy())
    return f
