"""Das Genko-Raster einer Seite (Seitenlayout ▸ Genko-Einstellung) als Zeichenanweisungen für ein ``RenderTarget``.

``raster``: je Zeile eine Reihe quadratischer Kästchen (ein Zeichen je Kästchen) mitten in der Rasterzeile, zwischen den Reihen ein Streifen,
dazu der Außenrahmen der Textfläche; ``unterstreichen``: eine Linie unter jeder Reihe; ``rahmen``: nur der Außenrahmen.
Maße aus ``PageSettings.genko_raster_px``; dieselben Rasterzeilen nutzt der Textsatz (``absatzlayout.py``)."""
from __future__ import annotations

from core.geometrie import Point, Rect
from core.layout.drucklayout.ausgabe import RenderTarget, Style, rgba

PX_JE_MM = 96.0 / 25.4
STRICH = 0.75                       # Linienbreite des Rasters in Bildpunkten
AUTOMATISCH = "#000000"             # Linienfarbe „Automatisch“


def textflaeche(page, seite: Rect) -> Rect:
    """Die Textfläche der Seite (innerhalb der Ränder) auf einer Seite mit dem Rechteck ``seite``."""
    return Rect(seite.x + page.margin_left_mm * PX_JE_MM, seite.y + page.margin_top_mm * PX_JE_MM, page.content_width_px, page.content_height_px)


def reihen(page, seite: Rect) -> list[tuple[float, float]]:
    """(Oberkante, Unterkante) der Kästchenreihe jeder Rasterzeile; das Kästchen ist quadratisch, höchstens so hoch wie die Rasterzeile."""
    raster = page.genko_raster_px()
    if raster is None:
        return []
    zelle, zeile = raster
    flaeche = textflaeche(page, seite)
    hoehe = min(zelle, zeile)
    anzahl = round(flaeche.height / zeile)
    return [(flaeche.y + i * zeile + (zeile - hoehe) / 2, flaeche.y + i * zeile + (zeile + hoehe) / 2) for i in range(anzahl)]


def zeichne(b: RenderTarget, page, seite: Rect) -> None:
    """Das Genko-Raster der Seite in seiner Art und Farbe; ohne Genko nichts."""
    raster = page.genko_raster_px()
    if raster is None:
        return
    art = page.genko.get("art") or "raster"
    stil = Style(color=rgba(page.genko.get("farbe") or AUTOMATISCH), width=STRICH)
    flaeche = textflaeche(page, seite)
    if art != "unterstreichen":
        b.draw_rect(flaeche, stil)
    if art == "rahmen":
        return
    links, rechts = flaeche.x, flaeche.x + flaeche.width
    for oben, unten in reihen(page, seite):
        b.draw_line(Point(links, unten), Point(rechts, unten), stil)
        if art != "raster":
            continue
        b.draw_line(Point(links, oben), Point(rechts, oben), stil)
        x = links + raster[0]
        while x < rechts - raster[0] / 2:
            b.draw_line(Point(x, oben), Point(x, unten), stil)
            x += raster[0]
