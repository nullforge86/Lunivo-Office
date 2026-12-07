"""SmartArt als Bild: zeichnen und die Rechtecke der Knoten, Bildfelder und Punkte bestimmen."""
from __future__ import annotations

from PySide6.QtGui import QImage
from PySide6.QtCore import QRectF
from writer.anbindung import smartart_beginnen
from writer.objektwerkzeuge.smartart import knotentext as _knotentext, knoten_von
import vcl.oberflaeche.rendering.smartart.smartart_zeichnen as zeichner


def zeichnen_mit_knoten(daten: dict) -> tuple[QImage, dict[str, QRectF]]:
    """Das SmartArt als Bild und dazu die Rechtecke aller Knoten (id → QRectF in Bildpunkten dieses Bildes)."""

    kn = knoten_von(daten)
    pts = [(k["ebene"], _knotentext(k)) for k in kn] or [(0, "…")]
    smartart_beginnen(kn, [k.get("format") for k in kn], daten.get("format") or {})
    zeichner._ZU.update(stil=int(daten.get("stil", 1)), rtl=bool(daten.get("rtl")), b=520, reg={}, ids=[k["id"] for k in kn], hier=daten.get("hierarchie", "standard"),
                        bilder=[k.get("bild") for k in kn], bildreg={}, punktreg={})
    img = zeichner._ZEICHNER.get(daten.get("layout", "Liste"), zeichner._pyramide)(daten, pts, 520)
    reg, letzt = dict(zeichner._ZU["reg"]), QRectF(0, 0, img.width(), img.height())
    for ident in zeichner._ZU["ids"]:                                                 # jeder Knoten hat ein Rechteck: sonst das des Knotens davor
        letzt = reg.setdefault(ident, letzt)
    return img, reg


def zeichnen(daten: dict) -> QImage:
    """SmartArt als Bild."""
    return zeichnen_mit_knoten(daten)[0]


def knoten_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, QRectF]:
    """id → QRectF der Knoten aus dem Zeichnen. Mit ``b``/``h`` (Größe des Objekts auf dem Blatt) umgerechnet in dessen Bildpunkte, sonst in
    Bildpunkten des gezeichneten Bildes."""
    img, reg = zeichnen_mit_knoten(daten)
    if not (b and h):
        return reg
    sx, sy = b / img.width(), h / img.height()
    return {k: QRectF(r.x() * sx, r.y() * sy, r.width() * sx, r.height() * sy) for k, r in reg.items()}


def bild_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, QRectF]:
    """id → QRectF des Bildfelds der Knoten (nur Layouts mit Bildfeld, sonst leer), umgerechnet wie ``knoten_rechtecke``."""
    img, _reg = zeichnen_mit_knoten(daten)
    felder = dict(zeichner._ZU["bildreg"])
    if not (b and h):
        return felder
    sx, sy = b / img.width(), h / img.height()
    return {k: QRectF(r.x() * sx, r.y() * sy, r.width() * sx, r.height() * sy) for k, r in felder.items()}


def punkt_rechtecke(daten: dict, b: float = 0, h: float = 0) -> dict[str, tuple[QRectF, bool]]:
    """id → (QRectF des Felds mit den Aufzählungspunkten des Knotens, Überschrift steht mit im Feld), umgerechnet wie ``knoten_rechtecke``."""
    img, _reg = zeichnen_mit_knoten(daten)
    felder = dict(zeichner._ZU["punktreg"])
    if not (b and h):
        return felder
    sx, sy = b / img.width(), h / img.height()
    return {k: (QRectF(r.x() * sx, r.y() * sy, r.width() * sx, r.height() * sy), kopf) for k, (r, kopf) in felder.items()}
