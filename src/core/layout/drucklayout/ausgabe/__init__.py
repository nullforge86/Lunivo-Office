"""Rendering-Schnittstelle ohne Qt. Die Layout-Schicht liefert Zeichenanweisungen, ein Backend setzt sie um:
``RasterZiel`` (``rasterziel.py``, Bild für die Zeichenfläche) und ``PdfZiel`` (``pdfziel.py``, PDF und Druck).

Maßgeblich ist ``DokumentRenderer`` (``renderer.py``) über ``core.dokument.Dokument`` und ``core.layout.LayoutErgebnis``."""
from core.layout.drucklayout.ausgabe.backend import ImageFill, LinearGradient, PatternFill, RadialGradient, RenderBackend, RenderTarget, Style, TextureFill, rgba
from .textpfad import TextAusKern, gemeinsame_engine, zeichne_text, zeichne_text_kontur

__all__ = ["ImageFill", "LinearGradient", "PatternFill", "RadialGradient", "RenderBackend", "RenderTarget", "Style", "TextureFill", "rgba",
           "TextAusKern", "gemeinsame_engine", "zeichne_text", "zeichne_text_kontur"]
