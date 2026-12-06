"""Textsatz-Schnittstelle ohne Qt (siehe ``dokumentation/architektur/qt-entkopplung.md``).

``TextLayoutEngine`` ist die Stelle, an der Zeilenumbruch, Glyphenpositionen und Schriftmaße herkommen. Die Umsetzung ist ``HarfBuzzEngine`` im Paket ``core.formatierung.schrift`` (Schriftdatenbank, HarfBuzz zum Formen, FreeType für Maße, Konturen und Raster). Zeilenumbruch und Absatzregeln gehören in diese Schicht, nicht in die Shaping-Bibliothek."""
from core.textsatz.engine import FontSpec, FontMetrics, GlyphPosition, LineBox, TextLayoutEngine
from .paragraph import Absatzsatz, Initialensatz, MIN_ZEILENBREITE, OBJEKT, Objekt, SatzZeile, TAB, absatz_setzen, zeilenhoehe
from .wortumbruch import LEERZEICHEN
from .zeilenumbruch import zeilen_umbrechen

__all__ = ["FontMetrics", "FontSpec", "GlyphPosition", "LineBox", "TextLayoutEngine", "Absatzsatz", "Initialensatz", "LEERZEICHEN", "MIN_ZEILENBREITE", "OBJEKT", "Objekt",
           "SatzZeile", "TAB", "absatz_setzen", "zeilen_umbrechen", "zeilenhoehe"]
