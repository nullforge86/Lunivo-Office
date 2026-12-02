"""Textsatz-Schnittstelle ohne Qt (siehe ``dokumentation/architektur/qt-entkopplung.md``).

``TextLayoutEngine`` ist die Stelle, an der Zeilenumbruch, Glyphenpositionen und Schriftmaße herkommen. Die Umsetzung ist ``HarfBuzzEngine`` im Paket ``core.formatierung.schrift`` (Schriftdatenbank, HarfBuzz zum Formen, FreeType für Maße, Konturen und Raster). Zeilenumbruch und Absatzregeln gehören in diese Schicht, nicht in die Shaping-Bibliothek."""
from core.textsatz.engine import FontSpec, FontMetrics, GlyphPosition, LineBox, TextLayoutEngine

__all__ = ["FontMetrics", "FontSpec", "GlyphPosition", "LineBox", "TextLayoutEngine",
           "Absatzsatz", "LEERZEICHEN", "MIN_ZEILENBREITE", "OBJEKT", "Objekt", "SatzZeile", "TAB", "absatz_setzen", "zeilen_umbrechen"]

# Erst beim ersten Zugriff geladen.
_SPAET: dict[str, tuple[str, str]] = {
    "Absatzsatz": ("paragraph", "Absatzsatz"), "MIN_ZEILENBREITE": ("paragraph", "MIN_ZEILENBREITE"), "OBJEKT": ("paragraph", "OBJEKT"),
    "Objekt": ("paragraph", "Objekt"), "SatzZeile": ("paragraph", "SatzZeile"), "TAB": ("paragraph", "TAB"), "absatz_setzen": ("paragraph", "absatz_setzen"),
    "LEERZEICHEN": ("wortumbruch", "LEERZEICHEN"), "zeilen_umbrechen": ("zeilenumbruch", "zeilen_umbrechen"),
}


def __getattr__(name: str):
    datei, original = _SPAET.get(name, (None, None))
    if datei == "paragraph":
        from . import paragraph as _datei
    elif datei == "wortumbruch":
        from . import wortumbruch as _datei
    elif datei == "zeilenumbruch":
        from . import zeilenumbruch as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert
