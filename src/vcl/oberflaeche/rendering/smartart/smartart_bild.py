"""SmartArt als Bild: Der Kern zeichnet das SmartArt und bestimmt die Rechtecke der Knoten, Bildfelder und Punktfelder; hier werden daraus
ein ``QImage`` und ``QRectF``."""
from __future__ import annotations

from PySide6.QtGui import QImage
from PySide6.QtCore import QRectF
from writer.anbindung import smartart_groesse, smartart_knoten, smartart_zeichnung
from vcl.oberflaeche.rendering.formen.grundlagen import raster_bild


def zeichnen(daten: dict) -> QImage:
    """SmartArt als Bild in seiner natürlichen Größe, gezeichnet vom Kern."""
    b, h = smartart_groesse(daten)
    return raster_bild(b, h, lambda flaeche: smartart_zeichnung(flaeche, (0, 0, b, h), daten))


def _qrect(r, sx: float, sy: float) -> QRectF:
    """Rechteck ``(x, y, b, h)`` des Kerns, mit den Faktoren umgerechnet, als ``QRectF``."""
    x, y, w, h = r
    return QRectF(x * sx, y * sy, w * sx, h * sy)


def _felder(daten: dict, b: float, h: float) -> tuple[dict, float, float]:
    """(Rechtecke des Kerns, Faktoren x und y): mit ``b``/``h`` (Größe des Objekts auf dem Blatt) in dessen Bildpunkte, sonst 1."""
    felder = smartart_knoten(daten)
    nb, nh = felder["groesse"]
    return felder, (b / nb if b and h else 1.0), (h / nh if b and h else 1.0)


def knoten_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, QRectF]:
    """id → QRectF der Knoten. Mit ``b``/``h`` (Größe des Objekts auf dem Blatt) umgerechnet in dessen Bildpunkte, sonst in Bildpunkten des
    natürlichen Bildes (``zeichnen``)."""
    felder, sx, sy = _felder(daten, b, h)
    return {k: _qrect(r, sx, sy) for k, r in felder["knoten"].items()}


def zeichnen_mit_knoten(daten: dict) -> tuple[QImage, dict[str, QRectF]]:
    """Das SmartArt als Bild und dazu die Rechtecke aller Knoten (id → QRectF in Bildpunkten dieses Bildes)."""
    return zeichnen(daten), knoten_rechtecke(daten)


def bild_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, QRectF]:
    """id → QRectF des Bildfelds der Knoten (nur Layouts mit Bildfeld, sonst leer), umgerechnet wie ``knoten_rechtecke``."""
    felder, sx, sy = _felder(daten, b, h)
    return {k: _qrect(r, sx, sy) for k, r in felder["bildfelder"].items()}


def punkt_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, tuple[QRectF, bool]]:
    """id → (QRectF des Felds mit den Aufzählungspunkten des Knotens, Überschrift steht mit im Feld), umgerechnet wie ``knoten_rechtecke``."""
    felder, sx, sy = _felder(daten, b, h)
    return {k: (_qrect(r, sx, sy), bool(kopf)) for k, (r, kopf) in felder["punktfelder"].items()}
