"""Rendering-Schnittstelle ohne Qt. Die Layout-Schicht liefert Zeichenanweisungen, ein Backend setzt sie um:
``RasterZiel`` (``rasterziel.py``, Bild für die Zeichenfläche) und ``PdfZiel`` (``pdfziel.py``, PDF und Druck).

Maßgeblich ist ``DokumentRenderer`` (``renderer.py``) über ``core.dokument.Dokument`` und ``core.layout.LayoutErgebnis``."""
from core.layout.drucklayout.ausgabe.backend import ImageFill, LinearGradient, PatternFill, RadialGradient, RenderBackend, RenderTarget, Style, TextureFill, rgba
from core.layout.drucklayout.ausgabe.renderer import DokumentRenderer
from core.layout.drucklayout.ausgabe.objekte import zeichne_auswahl, zeichne_cursor

__all__ = ["DokumentRenderer", "ImageFill", "LinearGradient", "PatternFill", "RadialGradient", "RenderBackend", "RenderTarget", "Style", "TextureFill", "rgba",
           "zeichne_auswahl", "zeichne_cursor", "RasterZiel", "PdfZiel"]


def __getattr__(name: str):
    if name == "RasterZiel":                              # erst beim ersten Zugriff laden
        from core.layout.drucklayout.ausgabe.rasterziel import RasterZiel
        return RasterZiel
    if name == "PdfZiel":
        from core.layout.drucklayout.ausgabe.pdfziel import PdfZiel
        return PdfZiel
    raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
