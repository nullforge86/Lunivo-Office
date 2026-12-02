"""Rendering-Schnittstelle ohne Qt. Die Layout-Schicht liefert Zeichenanweisungen, ein Backend setzt sie um:
``RasterZiel`` (``rasterziel.py``, Bild für die Zeichenfläche) und ``PdfZiel`` (``pdfziel.py``, PDF und Druck).

Maßgeblich ist ``DokumentRenderer`` (``renderer.py``) über ``core.dokument.Dokument`` und ``core.layout.LayoutErgebnis``."""
from core.layout.drucklayout.ausgabe.backend import ImageFill, LinearGradient, PatternFill, RadialGradient, RenderBackend, RenderTarget, Style, TextureFill, rgba
from core.layout.drucklayout.ausgabe.renderer import DokumentRenderer
from core.layout.drucklayout.ausgabe.objekte import zeichne_auswahl, zeichne_cursor
from .pdfziel import PdfZiel
from .rasterziel import RasterZiel

__all__ = ["DokumentRenderer", "ImageFill", "LinearGradient", "PatternFill", "RadialGradient", "RenderBackend", "RenderTarget", "Style", "TextureFill", "rgba",
           "zeichne_auswahl", "zeichne_cursor", "RasterZiel", "PdfZiel"]
