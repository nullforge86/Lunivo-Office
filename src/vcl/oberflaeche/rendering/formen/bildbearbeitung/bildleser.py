"""Bilder lesen: aus einer Datei oder aus eingebetteten Daten; Pixelformate direkt, EMF/WMF über den Interpreter des Kerns."""
from __future__ import annotations

from writer.werte import Bildfehler as BildFehler
from PySide6.QtGui import QImage
from vcl.oberflaeche.rendering.formen.bilddateien import _leer, _qimage
import os
from vcl.oberflaeche.rendering.formen.bilddateien import MAX_DATEI_BYTES, entpacken, merken
from vcl.oberflaeche.rendering.formen.flaechen import bild_aus_daten
from writer.funktionen.objekte import ist_metafile_emf, ist_metafile_wmf, metafile_rgba
import vcl.oberflaeche.rendering.formen.bilddateien as BD


def bild_aus_datei(pfad: str, still: bool = False) -> QImage:
    """Eine Bilddatei als QImage laden und ihr Original ablegen. Leeres QImage, wenn sie sich nicht lesen lässt;
    ``BildFehler`` mit Meldung, wenn sie zu groß ist (über ``MAX_DATEI_BYTES``); mit ``still`` stattdessen ein leeres QImage."""
    try:
        return _aus_datei(pfad)
    except BildFehler:
        if still:
            return QImage()
        raise


def _aus_datei(pfad: str) -> QImage:
    """Bild aus der Datei lesen; leer bei Fehlern."""
    try:
        groesse = os.path.getsize(pfad)
    except OSError:
        return QImage()
    if groesse > MAX_DATEI_BYTES:
        raise BildFehler(f"Die Bilddatei ist zu groß ({groesse // (1024 * 1024)} MB). Erlaubt sind höchstens {MAX_DATEI_BYTES // (1024 * 1024)} MB.")
    try:
        with open(pfad, "rb") as f:
            blob = entpacken(f.read())
    except OSError:
        return QImage()
    img = bild_lesen(blob)
    if img.isNull():
        img = QImage(pfad)                      # Rückfall: Qt entscheidet nach Dateiendung
        if not img.isNull():
            merken(img, blob)
    return img


def bild_lesen(blob: bytes) -> QImage:
    """Ein eingebettetes Bild lesen: Pixelformate direkt, EMF/WMF über den Interpreter des Kerns (auch gepackt als EMZ/WMZ). Leeres QImage, wenn es sich nicht lesen lässt."""
    if blob[:2] == b"\x1f\x8b":
        try:
            blob = BD.entpacken(blob)
        except BD.BildFehler:
            return QImage()
    if ist_metafile_emf(blob) or ist_metafile_wmf(blob):        # Metafile: zuerst als Vektor; leer gezeichnet → eingebettetes Bitmap (Rückfall)
        img = _qimage(metafile_rgba(blob)) or QImage()
        if not img.isNull() and not _leer(img):
            BD.merken(img, blob)
            return img
        roh = bild_aus_daten(blob)
        if not roh.isNull():
            return roh
        if not img.isNull():
            BD.merken(img, blob)
        return img
    return bild_aus_daten(blob)
