"""Bilddaten des Wasserzeichens kodieren und dekodieren."""
from __future__ import annotations
import base64
from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QRectF
from PySide6.QtGui import QImage, QPainter
from writer.anbindung import wasserzeichen
from vcl.oberflaeche.rendering.formen.grundlagen import raster_malen


def bild_zu_text(img: QImage) -> str:
    """Bild als Base64-Text."""
    ba = QByteArray()
    buf = QBuffer(ba); buf.open(QIODevice.WriteOnly)
    img.save(buf, "PNG")
    return base64.b64encode(bytes(ba)).decode("ascii")


def bild_aus_text(text: str) -> QImage:
    """Bild aus Base64-Text."""
    img = QImage()
    try:
        img.loadFromData(base64.b64decode(text))
    except (ValueError, TypeError):
        pass
    return img


def wasserzeichen_zeichnen(p: QPainter, w: dict | None, r: QRectF) -> None:
    """Das Wasserzeichen ``w`` auf die Seite ``r`` (96-dpi-Bildpunkte) zeichnen: Lage, Größe und Deckkraft rechnet ``core/layout/drucklayout/ausgabe/seite/wasserzeichen.py``, gezeichnet wird über das Backend."""
    raster_malen(p, r, lambda f: wasserzeichen(f, w, (r.x(), r.y(), r.width(), r.height())), rand=0.0)
