"""Rasterzeichenfläche, Teil Bilder: Bilder abtasten und setzen (mit Merker für fertig abgetastete deckende Bilder) und die Bildeffekte."""
from __future__ import annotations

from core.geometrie import Rect
from core.layout.drucklayout.ausgabe.rastergeometrie import _invers, _mal, _pt
from core.layout.drucklayout.ausgabe.bildabtastung import abtastpunkte, bilinear_einfach, mehrfach, naechster_nachbar
from core.layout.drucklayout.ausgabe.bilddecoder import rechteck_abgetastet
from core.layout.drucklayout.ausgabe.bildeffekte import skaliert
from core.layout.drucklayout.ausgabe.backend import rgba
import core.layout.drucklayout.ausgabe.bild3d as bildteile_bild3d
import core.layout.drucklayout.ausgabe.bildeffekte as bildteile_bildeffekte
import hashlib
import math


_FERTIGE_BILDER: dict = {}                                                   # fertig abgetastete deckende Bilder: Schlüssel → Pixelzeilen (``None``: nicht deckend)
_FERTIGE_BILDER_MAX_BYTES = 96 * 1024 * 1024


_UNBEKANNT = object()


def _fertig_merken(schluessel, zeilen: tuple) -> None:
    """Merkt die Pixelzeilen eines abgetasteten Bildes; die am längsten nicht gebrauchten weichen, wenn der Speicher voll ist."""
    _FERTIGE_BILDER[schluessel] = zeilen
    groesse = lambda z: sum(map(len, z)) if z else 0                          # noqa: E731
    gesamt = sum(groesse(z) for z in _FERTIGE_BILDER.values())
    while gesamt > _FERTIGE_BILDER_MAX_BYTES and len(_FERTIGE_BILDER) > 1:
        gesamt -= groesse(_FERTIGE_BILDER.pop(next(iter(_FERTIGE_BILDER))))


class RasterBilder:
    """Bilddarstellung des Rasterziels: Bilder, Pixelpuffer und Bildeffekte."""
    def draw_image(self, data: bytes, rect: Rect, smooth: bool = False, wash: float = 0.0, source_rect: Rect | None = None) -> None:
        """Bild in das Rechteck zeichnen."""
        quad = [(rect.x, rect.y), (rect.x + rect.width, rect.y), (rect.x + rect.width, rect.y + rect.height), (rect.x, rect.y + rect.height)]
        polys = [[_pt(self._m, x, y) for x, y in quad]]
        kasten = self._bild_kasten(data, rect, smooth, wash, source_rect)
        if kasten is None or _FERTIGE_BILDER.get(kasten[0], _UNBEKANNT) is None:      # ``None`` gemerkt: das Bild ist nicht deckend, sein Ergebnis hängt überall vom Untergrund ab
            self._bild_fuellen(data, rect, polys, True, smooth, wash, source_rect)
            return
        bild_schluessel, (x0, y0, x1, y1), rand, innen, geraet = kasten
        px, breite = self.px, self.b
        untergrund = hashlib.sha1()                                           # nur angeschnittene Randpixel mischen sich mit dem Untergrund: er gehört zum Schlüssel
        for ax, ay, bx, by in rand:
            for y in range(ay, by):
                untergrund.update(px[(y * breite + ax) * 4:(y * breite + bx) * 4])
        schluessel = (bild_schluessel, untergrund.digest())
        zeilen = _FERTIGE_BILDER.get(schluessel)
        if zeilen is None:                                                    # erstes Mal: abtasten und die fertigen Pixel merken
            bild = self._bild(data, rect.width * self._m[0] / (source_rect.width if source_rect is not None and source_rect.width > 0 else 1.0))
            if bild is None or min(bild[2][3::4]) < 255:
                _FERTIGE_BILDER[bild_schluessel] = None
                self._bild_fuellen(data, rect, polys, True, smooth, wash, source_rect)
                return
            if not self._bild_innen_schnell(bild, rect, smooth, wash, source_rect, innen, geraet, data):
                self._bild_fuellen(data, rect, polys, True, smooth, wash, source_rect)
            _fertig_merken(schluessel, tuple(bytes(px[(y * breite + x0) * 4:(y * breite + x1) * 4]) for y in range(y0, y1)))
            return
        _FERTIGE_BILDER[schluessel] = _FERTIGE_BILDER.pop(schluessel)         # zuletzt gebraucht nach hinten
        for y, zeile in zip(range(y0, y1), zeilen):                           # dasselbe Bild an derselben Stelle auf demselben Untergrund: die gemerkten Pixel zeilenweise setzen
            px[(y * breite + x0) * 4:(y * breite + x1) * 4] = zeile

    def _bild_kasten(self, data: bytes, rect: Rect, smooth: bool, wash: float, source_rect: Rect | None):
        """Für ein gerade liegendes Bild ohne Maske und Durchsicht: (Schlüssel, berührter Pixelkasten im Ausschnitt, Kästen der angeschnittenen Randpixel);
        sonst ``None``."""
        m = self._m
        if (self._clip[4] is not None or self._deckkraft != 1.0 or abs(m[1]) > 1e-9 or abs(m[2]) > 1e-9 or m[0] <= 0 or m[3] <= 0
                or rect.width <= 0 or rect.height <= 0):
            return None
        dx0, dy0 = _pt(m, rect.x, rect.y)
        dx1, dy1 = _pt(m, rect.x + rect.width, rect.y + rect.height)
        cx0, cy0, cx1, cy1 = self._clip[:4]
        x0, y0, x1, y1 = max(math.floor(dx0), cx0), max(math.floor(dy0), cy0), min(math.ceil(dx1), cx1), min(math.ceil(dy1), cy1)      # alle berührten Pixel
        if x1 <= x0 or y1 <= y0:
            return None
        ix0, iy0 = min(x1, max(x0, math.ceil(dx0 - 1e-6))), min(y1, max(y0, math.ceil(dy0 - 1e-6)))                                    # darin die voll gedeckten
        ix1, iy1 = max(ix0, min(x1, math.floor(dx1 + 1e-6))), max(iy0, min(y1, math.floor(dy1 + 1e-6)))
        quelle = None if source_rect is None else (source_rect.x, source_rect.y, source_rect.width, source_rect.height)
        schluessel = (hashlib.sha1(data).hexdigest(), m, (rect.x, rect.y, rect.width, rect.height), smooth, wash, quelle, (x0, y0, x1, y1))
        rand = [k for k in ((x0, y0, x1, iy0), (x0, iy1, x1, y1), (x0, iy0, ix0, iy1), (ix1, iy0, x1, iy1)) if k[2] > k[0] and k[3] > k[1]]
        return schluessel, (x0, y0, x1, y1), rand, (ix0, iy0, ix1, iy1), (dx0, dy0, dx1, dy1)

    def _bild_innen_schnell(self, bild, rect: Rect, smooth: bool, wash: float, source_rect: Rect | None, innen, geraet, data: bytes) -> bool:
        """Ein deckendes Bild: die voll gedeckten Pixel ``innen`` in einem Zug abtasten und setzen (dieselben Abtastpunkte wie in ``_bild_fuellen``), die
        Randpixel wie sonst zeichnen. → ``False``, wenn dieser Weg nicht passt (dann zeichnet der Aufrufer wie bisher)."""
        bw, bh, daten = bild
        ix0, iy0, ix1, iy1 = innen
        sx, sy = math.hypot(self._m[0], self._m[1]), math.hypot(self._m[2], self._m[3])
        u0, v0, du, dv = (0.0, 0.0, 1.0, 1.0) if source_rect is None else (source_rect.x, source_rect.y, source_rect.width, source_rect.height)
        schritt = max((bw * du) / max(1.0, rect.width * sx), (bh * dv) / max(1.0, rect.height * sy))
        inv = _invers(_mal(self._m, (rect.width, 0.0, 0.0, rect.height, rect.x, rect.y)))
        if wash or inv is None:                                                   # „Auswaschen“ hellt je Pixel auf: bleibt beim bisherigen Weg
            return False
        if not smooth or schritt >= 1.6 or ix1 <= ix0 or iy1 <= iy0:              # hart abgetastet oder verkleinert: bleibt beim bisherigen Weg
            return False
        fa, fb = inv[0] * du * bw, inv[3] * dv * bh                               # Bildpixel je Gerätepixel
        fertig = rechteck_abgetastet(bw, bh, daten, ix1 - ix0, iy1 - iy0, fa, fa * ix0 + inv[4] * du * bw + u0 * bw,
                                     fb, fb * iy0 + inv[5] * dv * bh + v0 * bh)
        if fertig is None:
            return False
        px, breite, n = self.px, self.b, (ix1 - ix0) * 4
        for k, y in enumerate(range(iy0, iy1)):
            px[(y * breite + ix0) * 4:(y * breite + ix1) * 4] = fertig[k * n:(k + 1) * n]
        dx0, dy0, dx1, dy1 = geraet
        streifen = [[(ax, ay), (bx, ay), (bx, by), (ax, by)] for ax, ay, bx, by in
                    ((dx0, dy0, dx1, iy0), (dx0, iy1, dx1, dy1), (dx0, iy0, ix0, iy1), (ix1, iy0, dx1, iy1)) if bx > ax and by > ay]
        if streifen:
            self._bild_fuellen(data, rect, streifen, True, smooth, wash, source_rect)
        return True

    def _bild_fuellen(self, data: bytes, rect: Rect, polys: list, gerade: bool, smooth: bool = True, wash: float = 0.0, source_rect: Rect | None = None, fertig=None) -> None:
        """Bild in die Polygone füllen, mit Glättung, Aufhellung und Ausschnitt."""
        sx, sy = math.hypot(self._m[0], self._m[1]), math.hypot(self._m[2], self._m[3])
        bild = fertig if fertig is not None else self._bild(data, rect.width * sx / (source_rect.width if source_rect is not None and source_rect.width > 0 else 1.0))
        if bild is None or rect.width <= 0 or rect.height <= 0:
            self.hinweise.append("Ein Bild in einem Format, das hier nicht gelesen wird (PNG und sequenzielles JPEG), steht als Platzhalter.")
            self._fuellen(polys, gerade, farbe=(232, 232, 236, 255))
            return
        bw, bh, _daten = bild
        quelle = (0.0, 0.0, 1.0, 1.0) if source_rect is None else (source_rect.x, source_rect.y, source_rect.width, source_rect.height)
        inv = _invers(_mal(self._m, (rect.width, 0.0, 0.0, rect.height, rect.x, rect.y)))
        if inv is None:
            return
        schritt = max((bw * quelle[2]) / max(1.0, rect.width * sx), (bh * quelle[3]) / max(1.0, rect.height * sy))
        taps = abtastpunkte(schritt)
        weiss = max(0.0, min(1.0, wash))
        if len(taps) == 1 and not (smooth and schritt < 1.6):                  # Schnellpfad: eine Abtastung, nächster Nachbar
            shader = naechster_nachbar(bild, inv, quelle, taps[0], weiss)
        elif len(taps) == 1 and smooth:                                        # Schnellpfad: bilinear, eine Abtastung
            shader = bilinear_einfach(bild, inv, quelle, taps[0], weiss)
        else:
            shader = mehrfach(bild, inv, quelle, taps, weiss, smooth and schritt < 1.6)
        self._fuellen(polys, gerade, shader=shader)

    # ---- Bildeffekte ----
    def _massstab(self) -> float:
        """Maßstab der aktuellen Matrix."""
        return math.sqrt(abs(self._m[0] * self._m[3] - self._m[1] * self._m[2])) or 1.0

    def _bild_in_groesse(self, data: bytes, rect: Rect):
        """Bild auf die Pixelgröße des Rechtecks dekodieren."""
        sc = self._massstab()
        w, h = max(1, int(round(rect.width * sc))), max(1, int(round(rect.height * sc)))
        bild = self._bild(data, float(w))
        if bild is None or w * h > 6_000_000:
            return None
        return w, h, skaliert(bild[0], bild[1], bild[2], w, h)

    def _puffer_zeichnen(self, w: int, h: int, puffer, rect: Rect) -> None:
        """Pixelpuffer als Bild in das Rechteck zeichnen."""
        quad = [(rect.x, rect.y), (rect.x + rect.width, rect.y), (rect.x + rect.width, rect.y + rect.height), (rect.x, rect.y + rect.height)]
        self._bild_fuellen(b"", rect, [[_pt(self._m, x, y) for x, y in quad]], True, True, 0.0, None, (w, h, puffer))

    def apply_image_effects(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> tuple[bytes, bool]:
        """Bildeffekte in die Pixel rechnen."""
        if effects.get("korrektur") or effects.get("weich") or bildteile_bild3d.braucht_nachbearbeitung(effects):
            g = self._bild_in_groesse(data, rect)
            if g is not None:
                w, h, pix = g
                sc = self._massstab()
                if effects.get("korrektur"):                                     # Helligkeit und Kontrast der Bildtools
                    pix = bildteile_bildeffekte.korrigiert(pix, **effects["korrektur"])
                if effects.get("weich"):
                    pix = bildteile_bildeffekte.weiche_kanten(pix, w, h, ellipse, float(effects["weich"].get("radius", 6.0)) * bildteile_bildeffekte.PX_PT * sc)
                if bildteile_bild3d.braucht_nachbearbeitung(effects):                    # oberer Abschluss und Drehung im Raum
                    pix, ellipse = bildteile_bild3d.nachbearbeitet(pix, w, h, ellipse, effects, sc), False
                return bildteile_bildeffekte.png_bytes(w, h, pix), ellipse
        return data, ellipse

    def draw_effects_behind(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> None:
        """Leuchten, Schatten und Spiegelung hinter dem Bild (in dieser Reihenfolge)."""
        if not (effects.get("leuchten") or effects.get("schatten") or effects.get("reflektion") or bildteile_bild3d.hat_extrusion(effects)):
            return
        g = self._bild_in_groesse(data, rect)
        if g is None:
            return
        w, h, pix = g
        if bildteile_bild3d.dreht(effects.get("drehung")):                                           # Schatten, Leuchten und Tiefe gehören zur gedrehten Form
            pix, ellipse = bildteile_bild3d.gedreht(pix, w, h, ellipse, {**effects["drehung"], "text_gerade": False}), False
        sc = self._massstab()
        dreh = effects.get("drehung") or {}
        boden = max(0.0, float(dreh.get("boden", 0.0))) * bildteile_bildeffekte.PX_PT

        def rgb(text, standard):
            """Farbtext in RGB wandeln; bei Fehler der Standardwert."""
            try:
                return rgba(text or standard)[:3]
            except (ValueError, IndexError, TypeError):
                return rgba(standard)[:3]
        leu = effects.get("leuchten")
        if leu:
            rad = float(leu.get("groesse", 8.0)) * bildteile_bildeffekte.PX_PT * sc
            W, H, puffer, pad = bildteile_bildeffekte.schatten_bild(pix, w, h, ellipse, rgb(leu.get("farbe"), "#4472c4"), max(0.0, min(1.0, 1 - leu.get("transparenz", 60) / 100)),
                                                         rad * 0.9, 1.0 + 2 * rad / max(w, h))
            self._puffer_zeichnen(W, H, puffer, Rect(rect.x - pad / sc, rect.y - pad / sc, W / sc, H / sc))
        sch = effects.get("schatten")
        if sch:
            weich = float(sch.get("weich", 4.0)) * bildteile_bildeffekte.PX_PT * sc
            W, H, puffer, pad = bildteile_bildeffekte.schatten_bild(pix, w, h, ellipse, rgb(sch.get("farbe"), "#000000"), max(0.0, min(1.0, 1 - sch.get("transparenz", 60) / 100)),
                                                         weich, max(0.2, sch.get("groesse", 100) / 100.0))
            a = math.radians(float(sch.get("winkel", 45)))
            d = float(sch.get("abstand", 4.0)) * bildteile_bildeffekte.PX_PT
            self._puffer_zeichnen(W, H, puffer, Rect(rect.x - pad / sc + math.cos(a) * d, rect.y - pad / sc + math.sin(a) * d + boden, W / sc, H / sc))
        if bildteile_bild3d.hat_extrusion(effects):                                                  # 3D-Format: Tiefe, Kontur, unterer Abschluss
            W, H, puffer, pad = bildteile_bild3d.extrusion(pix, w, h, ellipse, effects.get("d3") or {}, effects.get("drehung") or None, sc)
            self._puffer_zeichnen(W, H, puffer, Rect(rect.x - pad / sc, rect.y - pad / sc, W / sc, H / sc))
        refl = effects.get("reflektion")
        if refl:
            hoehe = max(1, int(h * refl.get("groesse", 50) / 100.0))
            W, H, puffer = bildteile_bildeffekte.reflektion_bild(pix, w, h, ellipse, hoehe, max(0.0, min(1.0, 1 - refl.get("transparenz", 50) / 100)))
            self._puffer_zeichnen(W, H, puffer, Rect(rect.x, rect.y + rect.height + float(refl.get("abstand", 0.0)) * bildteile_bildeffekte.PX_PT + boden, W / sc, H / sc))
