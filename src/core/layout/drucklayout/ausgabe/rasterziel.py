"""Rasterzeichenfläche des Kerns: ein ``RenderBackend``, das Seiten ohne Qt und ohne weitere Bibliothek in ein RGBA-Bild zeichnet (Editor-Ansicht, Druck, Bildexport).

Alles Gezeichnete besteht aus Pfaden: Glyphen (Konturen aus dem Textsatz-Kern), Formen, Linien (Strichgeometrie mit Enden, Ecken und Strichmustern) und Bildern
(abgetastet nach der Abbildung). Abdeckung: Scanline mit vier Teilzeilen je Pixelzeile und exakter Abdeckung in x. Ausschnitte sind Rechtecke oder Masken, Deckkraft multipliziert,
Verschiebung, Drehung und Spiegelung wirken über eine Matrix. Die Rasterung auf Ausgabepixel passiert erst hier, nicht im Layout."""
from __future__ import annotations

import hashlib
import zlib
import math

from core.geometrie import Rect
from core.layout.drucklayout.ausgabe.backend import RenderBackend
from core.layout.drucklayout.ausgabe.bilddecoder import raster_dekodieren
from core.layout.drucklayout.ausgabe.metafile import ist_emf, ist_wmf, emf_kopf, wmf_kopf, begrenzt, emf_zeichnen, wmf_zeichnen
from core.layout.drucklayout.ausgabe.svg import ist_svg, svg_masse, svg_zeichnen
from core.layout.drucklayout.ausgabe.textpfad import TextAusKern, gemeinsame_engine
from core.layout.drucklayout.ausgabe.rasterflaeche import RasterFlaeche
from core.layout.drucklayout.ausgabe.rasterpfade import RasterPfade
from core.layout.drucklayout.ausgabe.rasterbilder import RasterBilder


class RasterZiel(RasterFlaeche, RasterPfade, RasterBilder, TextAusKern, RenderBackend):
    """Zeichenziel, das auf eine Pixelfläche zeichnet (Pfade, Bilder, Text)."""
    glyphen_aus_kern = False                                                  # Text kommt als Glyphenpfade (``zeichne_text``)

    def __init__(self, engine, breite_px: float, hoehe_px: float, massstab: float = 1.0, papier: tuple = (255, 255, 255, 255)):
        """Pixelfläche mit Maßstab und Papierfarbe anlegen."""
        self.engine = engine
        self.b, self.h = max(1, round(breite_px * massstab)), max(1, round(hoehe_px * massstab))
        self.px = bytearray(bytes(papier) * (self.b * self.h))
        self._m = (massstab, 0.0, 0.0, massstab, 0.0, 0.0)
        self._clip = (0, 0, self.b, self.h, None)
        self._deckkraft = 1.0
        self._stapel: list = []
        self._bilder: dict = {}
        self.hinweise: list[str] = []

    def als_rgba(self) -> tuple[int, int, bytes]:
        """Breite, Höhe und RGBA-Bytes der Fläche."""
        return self.b, self.h, bytes(self.px)

    # ---- Bilder ----
    def _bild(self, daten: bytes, ziel_breite: float):
        """Bild dekodieren, auf die Zielbreite abgestuft; Ergebnisse werden gemerkt."""
        gruppe = 0 if ziel_breite <= 0 else min(4, max(0, int(math.log2(max(1.0, ziel_breite / 64.0)))))
        schluessel = (hashlib.sha1(daten).hexdigest(), gruppe)
        if schluessel not in self._bilder:
            self._bilder[schluessel] = bild_dekodieren(daten, ziel_breite * 1.0 if ziel_breite > 0 else None)
        return self._bilder[schluessel]


# ---- Bilder lesen: Rasterformate über den Decoder, Vektorformate (EMF, WMF, SVG) über ihre Interpreter auf ein eigenes Rasterziel ----

def _entpackt(daten: bytes) -> bytes | None:
    """gzip-gepackte Vektorbilder (EMZ, WMZ, SVGZ) entpacken; höchstens 64 MB (Schutz vor gepackten Bomben)."""
    try:
        o = zlib.decompressobj(16 + zlib.MAX_WBITS)
        roh = o.decompress(daten, 64_000_000)
        return roh if not o.unconsumed_tail else None
    except zlib.error:
        return None


def _vektor(daten: bytes, ziel_breite: float | None):
    """EMF, WMF und SVG (auch gepackt) über die Interpreter des Kerns, gerastert; ``None``, wenn es kein solches Bild ist."""
    if daten[:2] == b"\x1f\x8b":
        daten = _entpackt(daten) or b""
    if ist_emf(daten) or ist_wmf(daten):
        return metafile_rgba(daten)
    if ist_svg(daten):
        return svg_rgba(daten, int(ziel_breite or 0))
    return None


def bild_dekodieren(daten: bytes, ziel_breite: float | None = None):
    """Bild (PNG, JPEG, …) in Pixel dekodieren; ``None``, wenn es nicht lesbar ist."""
    if daten[:8] != b"\x89PNG\r\n\x1a\n" and daten[:2] != b"\xff\xd8":
        try:
            erg = _vektor(daten, ziel_breite)
        except Exception:
            erg = None
        if erg is not None:
            return erg
    return raster_dekodieren(daten, ziel_breite)


def metafile_rgba(blob: bytes, breite_px: int = 0, hoehe_px: int = 0, engine=None):
    """Das EMF oder WMF gerastert: ``(breite, hoehe, RGBA)`` (doppelt so fein wie 96 dpi, höchstens ``MAX_SEITE_PX``); ``None``, wenn es kein lesbares Metafile ist."""
    if ist_emf(blob):
        kopf = emf_kopf(blob)
        if kopf is None:
            return None
        gross = (kopf[1].width / 2540 * 96 * 2, kopf[1].height / 2540 * 96 * 2) if kopf[1].width > 0 and kopf[1].height > 0 else (400.0, 400.0)
        zeichne = emf_zeichnen
    elif ist_wmf(blob):
        kopf = wmf_kopf(blob)
        if kopf is None:
            return None
        gross = (kopf[2][0] * 2, kopf[2][1] * 2)
        zeichne = wmf_zeichnen
    else:
        return None
    if not breite_px or not hoehe_px:
        breite_px, hoehe_px = begrenzt(*gross)
    if engine is None:
        engine = gemeinsame_engine()
    ziel = RasterZiel(engine, breite_px, hoehe_px, 1.0, (255, 255, 255, 0))
    if not zeichne(blob, ziel, Rect(0, 0, breite_px, hoehe_px), engine):
        return None
    b, h, roh = ziel.als_rgba()
    return b, h, bytearray(roh)


def svg_rgba(daten: bytes, breite_px: int = 0, engine=None):
    """Das SVG gerastert: ``(breite, hoehe, RGBA)``; Größe aus ``width``/``height``/``viewBox`` (mindestens doppelt so fein wie 96 dpi, höchstens 3000 Pixel); sonst ``None``."""
    masse = svg_masse(daten) or (300.0, 150.0)
    f = max(2.0, breite_px / masse[0]) if breite_px else 2.0
    b, h = max(1, round(masse[0] * f)), max(1, round(masse[1] * f))
    k = min(1.0, 3000 / max(b, h))
    b, h = max(1, round(b * k)), max(1, round(h * k))
    if engine is None:
        engine = gemeinsame_engine()
    ziel = RasterZiel(engine, b, h, 1.0, (255, 255, 255, 0))
    if not svg_zeichnen(daten, ziel, Rect(0, 0, b, h), engine):
        return None
    bb, hh, roh = ziel.als_rgba()
    return bb, hh, bytearray(roh)
