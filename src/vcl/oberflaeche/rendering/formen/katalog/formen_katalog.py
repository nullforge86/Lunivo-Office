"""Die Formen der Galerie Einfügen ▸ Formen für die Oberfläche: Namen nach Gruppen und der Umriss jeder Form als ``QPainterPath`` für Galerie- und
Vorschaubilder. Die Geometrie rechnet allein der Kern (``core/geometrie/formenkatalog.py``); hier werden seine Pfadanweisungen nur in einen Qt-Pfad übertragen.

    form_pfad("Fünfeck", QRectF(0, 0, 100, 80))    # → QPainterPath
    ist_linie("Pfeil")                             # True: nur Strich, keine Füllung
"""
from __future__ import annotations

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QPainterPath

from writer.anbindung import formenkatalog, formenkatalog_anpassung, formenkatalog_linie, formenkatalog_pfad, formenkatalog_vereinigt

KATEGORIEN: list[tuple[str, list[str]]] = [(gruppe, list(formen)) for gruppe, formen in formenkatalog()]
_ALLE = frozenset(n for _g, formen in KATEGORIEN for n in formen)


def namen() -> list[str]:
    """Namen aller Formen."""
    return [n for _g, formen in KATEGORIEN for n in formen]


def form_vorhanden(name: str) -> bool:
    """Wahr, wenn es die Form gibt."""
    return name in _ALLE


def ist_linie(name: str) -> bool:
    """Wahr, wenn die Form eine Linie ist."""
    return formenkatalog_linie(name)


def anpassbar(name: str) -> bool:
    """Hat die Form Anpassungsgriffe (siehe ``formen_anpassen``)?"""
    return name in _ALLE and bool(formenkatalog_anpassung(name)[0])


def form_pfad(name: str, r: QRectF, adj=None) -> QPainterPath:
    """Der Pfad der Form in ``r``; ``adj`` = Parameter der Anpassungsgriffe (fehlt er, gilt die Standardform)."""
    p = QPainterPath()
    for art, *werte in formenkatalog_pfad(name, r.x(), r.y(), r.width(), r.height(), tuple(adj or ())) or ():
        if art == "M":
            p.moveTo(*werte)
        elif art == "L":
            p.lineTo(*werte)
        elif art == "C":
            p.cubicTo(*werte)
        elif art == "Z":
            p.closeSubpath()
    if formenkatalog_vereinigt(name):                                # Wolke, Legenden: eine Außenlinie ohne innere Kanten
        p.setFillRule(Qt.WindingFill)
        p = p.simplified()
    return p
