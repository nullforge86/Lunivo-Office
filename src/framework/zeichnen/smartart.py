"""SmartArt zeichnen: Der Kern zeichnet das ganze SmartArt (Formen, Pfeile, Text, Bilder der Knoten) und bestimmt die Lage der Knoten; die
Oberfläche bekommt das Rasterbild, die natürliche Größe und die Rechtecke als einfache Werte."""
from __future__ import annotations

from collections.abc import Mapping

from framework.schnittstellen.datentypen import Daten, auftauen, fest
from framework.zeichnen.raster import Flaeche, Rasterbild, Rechteck, _malen, _rect
from core.objekte.smartart import smartart_groesse as _groesse, smartart_knoten as _knoten, zeichne_smartart
from core.formatierung.schrift import standard_engine


def smartart_zeichnung(flaeche: Flaeche, r: Rechteck, daten: Mapping[str, Daten]) -> Rasterbild:
    """Das SmartArt ``daten`` in ``r``: sein natürliches Bild (``smartart_groesse``) auf ``r`` gestreckt."""
    d = auftauen(daten)
    return _malen(flaeche, lambda z: zeichne_smartart(z, _rect(r), d, standard_engine()))


def smartart_groesse(daten: Mapping[str, Daten]) -> tuple[float, float]:
    """Natürliche Größe des SmartArt (Breite, Höhe) in Bildpunkten."""
    b, h = _groesse(auftauen(daten))
    return float(b), float(h)


def smartart_knoten(daten: Mapping[str, Daten]) -> Mapping[str, Daten]:
    """Rechtecke ``(x, y, b, h)`` in natürlichen Bildpunkten: ``knoten`` (id → Rechteck), ``bildfelder`` (id → Rechteck), ``punktfelder``
    (id → (Rechteck, Überschrift steht mit im Feld)) und ``groesse`` (Breite, Höhe)."""
    return fest(_knoten(auftauen(daten)))
