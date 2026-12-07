"""Füllbilder als Text in den Objektdaten: ein Bild verkleinert als PNG kodieren und wieder lesen."""
from __future__ import annotations

from PySide6.QtCore import QBuffer, QByteArray, QIODevice, Qt
from PySide6.QtGui import QImage
import base64


_BILDER: dict = {}                                                  # Text einer Bildfüllung → fertiges Bild (kleiner Zwischenspeicher der Oberfläche)


def bild_kodieren(img: QImage, laengste_seite: int = 256) -> str:
    """Ein Füllbild für die Daten des Diagramms: höchstens ``laengste_seite`` Bildpunkte, PNG, als Text (steckt im „lunivo:“-Titel der DOCX-Datei)."""
    if img.isNull():
        return ""
    if max(img.width(), img.height()) > laengste_seite:
        img = img.scaled(laengste_seite, laengste_seite, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    ba = QByteArray(); buf = QBuffer(ba); buf.open(QIODevice.WriteOnly); img.save(buf, "PNG"); buf.close()
    return base64.b64encode(bytes(ba)).decode("ascii")


def bild_dekodieren(text: str) -> QImage:
    """Bild aus Base64-Text (zwischengespeichert)."""
    if text not in _BILDER:
        img = QImage()
        try:
            img.loadFromData(base64.b64decode(text), "PNG")
        except (ValueError, TypeError):
            pass
        if len(_BILDER) > 16:
            _BILDER.clear()
        _BILDER[text] = img
    return _BILDER[text]
