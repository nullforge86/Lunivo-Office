"""Form einfügen: das Vorschaubild einer Form. Umriss und Zeichnen gehören dem Kern (wie im Dokument); hier entsteht nur das Rasterbild für die Oberfläche."""
from __future__ import annotations
from PySide6.QtGui import QImage
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.rendering.formen.grundlagen import raster_bild
from writer.anbindung import form


TEXTFELD_VERTIKAL = "Textfeld vertikal"


def form_bild(art: str, breite: int = 240, hoehe: int = 140, fuell: str = Farbe.AKZENT_DUNKEL, linie: str = Farbe.FORM_LINIE,
              strich: float = 2.0, text: str = "", skala: float = 1.0, adj=None, fuell_art: str = "", punkte=None) -> QImage:
    """``skala``: Bild in dieser Auflösung (Maße und Strich bleiben logisch, das Bild ist ``skala``-mal so groß) — für scharfe freie Formen.
    ``adj``: Parameter der Anpassungsgriffe; ``fuell_art``: Verlauf der Füllung; ``punkte``: Punktliste einer Freiform. Umriss und Zeichnen: der Kern."""
    strich = max(float(strich), 1.0)                         # eine Haarlinie (Word: 0,25–0,75 pt) bleibt auf dem Bildschirm mindestens einen Bildpunkt dick
    x, y, w, h = strich, strich, breite - 2 * strich, hoehe - 2 * strich
    return raster_bild(breite, hoehe, lambda f: form(f, art, tuple(adj or ()), tuple(tuple(e[:3]) for e in punkte or ()), art == TEXTFELD_VERTIKAL, (x, y, w, h),
                                                     fuell, fuell_art, linie, strich, text), faktor=skala)
