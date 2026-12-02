"""Tür des Pakets ``core.layout.drucklayout.ausgabe.objekte.renderer``: der Objektrenderer, der Formen, Bilder, Diagramme und Text in Objekten zusammen zeichnet. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .objektrenderer import zeichne_objekt, zeichne_textfeld, zeichne_wordart

__all__ = ["zeichne_objekt", "zeichne_textfeld", "zeichne_wordart"]
