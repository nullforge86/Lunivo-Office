"""Wordart einfuegen: aus ``vcl.oberflaeche.rendering.formen.bedienung.einfuegen`` herausgelöst."""
from __future__ import annotations
from PySide6.QtGui import QImage
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.rendering.formen.grundlagen import raster_bild
from writer.anbindung import wordart_masse, wordart_stil, wordart


def wordart_vorlage_bild(text: str, nr: int, schrift: str = "Liberation Sans", pt: int = 48, fuell: str | None = None) -> QImage:
    """WordArt nach einem der 15 Stile der Galerie: Füllverlauf, Kontur und Schatten (gezeichnet über ``core/layout/drucklayout/ausgabe/text/wordart.py``);
    ``fuell``: eigene Füllfarbe statt des Verlaufs."""
    b, h = wordart_masse(text, schrift, pt)
    return raster_bild(b, h, lambda f: wordart(f, text, nr, schrift, pt, fuell))


def wordart_bild(text: str, stil: str = "Verlauf", schrift: str = "Liberation Sans", pt: int = 48, farbe: str = Farbe.AKZENT,
                 vorlage: int | None = None) -> QImage:
    """WordArt in einem der älteren Stile (Verlauf, Schatten, Umriss, Regenbogen, Welle) oder nach einer Vorlage der Galerie; gezeichnet vom Kern."""
    if vorlage is not None:
        return wordart_vorlage_bild(text, vorlage, schrift, pt)
    breite, hoehe, roh = wordart_stil(text, stil, schrift, pt, farbe, tuple(Farbe.REGENBOGEN))
    return QImage(roh, breite, hoehe, breite * 4, QImage.Format_RGBA8888).copy()
