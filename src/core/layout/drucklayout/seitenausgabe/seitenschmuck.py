"""Seitenschmuck: Seitenfarbe, Genko-Raster, Seitenrahmen und Wasserzeichen einer Seite in der richtigen Reihenfolge und Schicht (hinter oder vor dem Text)."""
from __future__ import annotations

from core.geometrie import Rect
import core.layout.drucklayout.seitenausgabe.genko as GK
import core.layout.drucklayout.seitenausgabe.seitenrahmen as SR
import core.layout.drucklayout.seitenausgabe.wasserzeichen as WZ
from core.layout.drucklayout.ausgabe import RenderTarget, Style, rgba
from core.textsatz import TextLayoutEngine

PX_JE_MM = 96.0 / 25.4


def zeichne_seitenschmuck(b: RenderTarget, engine: TextLayoutEngine, page, hintergrund: bool = True, flaeche: Rect | None = None, rahmen: str = "immer",
                          wasserzeichen: bool = True) -> None:
    """Seitenfarbe, Seitenrahmen und Wasserzeichen. Maße in 96-dpi-Bildpunkten, Ursprung links oben; ``flaeche`` überschreibt das Seitenrechteck.
    ``rahmen``: der Rahmen liegt über dem Text (``"vorn"``) oder dahinter (``"hinten"``, „Immer im Vordergrund anzeigen“ aus); ``"immer"`` zeichnet ihn in jedem Fall."""
    r = flaeche or Rect(0, 0, page.width_mm * PX_JE_MM, page.height_mm * PX_JE_MM)
    if hintergrund and page.color:
        b.draw_rect(r, Style(color=rgba(page.color), width=0, filled=True))
    if hintergrund and page.genko:                                  # das Genko-Raster liegt hinter dem Text
        GK.zeichne(b, page, r)
    rb = page.border
    if rb and (rahmen == "immer" or (rahmen == "vorn") == bool(rb.get("vordergrund", True))):
        SR.zeichnen(b, rb, page, r)
    if wasserzeichen and page.watermark:
        WZ.zeichne(b, engine, page.watermark, r)
