"""Zeichenbereich und Formgruppen als Bild zeichnen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from PySide6.QtGui import QColor, QImage, QPainter
from PySide6.QtCore import QRectF
from vcl.oberflaeche.rendering.formen.grundlagen import _leer
from writer.anbindung import gruppen_abstand, standard_aus_formen_daten as standard
import vcl.oberflaeche.rendering.formen.einfuegen.form_einfuegen as FE


def _zeichnen(d: dict) -> QImage:
    """Form zu den Daten als Bild."""
    return FE.form_bild(d["form"], d["breite"], d["hoehe"], d["fuell"], d["linie"], d["strich"], d["text"], adj=d.get("adj"),
                       fuell_art=d.get("fuell_art") or "", punkte=d.get("punkte"))


def _gruppe_zeichnen(kinder: list[dict]) -> QImage:
    """Mehrere Formen zu einem Bild zusammensetzen."""
    bilder = [_zeichnen(k) for k in kinder]
    b = sum(i.width() for i in bilder) + gruppen_abstand() * (len(bilder) - 1)
    h = max(i.height() for i in bilder)
    img = _leer(b, h)
    p = QPainter(img)
    x = 0
    for i in bilder:
        p.drawImage(x, (h - i.height()) // 2, i)
        x += i.width() + gruppen_abstand()
    p.end()
    return img


def zeichenbereich_bild(d: dict, skala: float = 1.0) -> QImage:
    """Der Bereich ``d`` (``breite``, ``hoehe``, ``kinder``) als Bild, ``skala``-fach aufgelöst (Maße bleiben logisch)."""
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QPen
    b, h = int(d.get("breite", 567)), int(d.get("hoehe", 302))
    img = _leer(max(1, round(b * skala)), max(1, round(h * skala)))
    p = QPainter(img); p.setRenderHint(QPainter.Antialiasing)
    p.scale(skala, skala)
    p.setPen(QPen(QColor(Farbe.GRAU_HELL), 1, Qt.DashLine)); p.drawRect(QRectF(0.5, 0.5, b - 1, h - 1))
    for k in d.get("kinder", []):
        f = {**standard(), **k}
        bild = FE.form_bild(f["form"], int(f["breite"]), int(f["hoehe"]), f["fuell"], f["linie"], float(f["strich"]), f["text"], skala=skala)
        p.drawImage(QRectF(float(f["x"]), float(f["y"]), float(f["breite"]), float(f["hoehe"])), bild)
    p.end()
    return img
