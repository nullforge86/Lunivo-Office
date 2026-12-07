"""Rasterzeichenfläche, Teil Fläche: Zustand (Matrix, Ausschnitt, Deckkraft) und die Abdeckung – Scanline mit Teilzeilen, Mischen der Pixel."""
from __future__ import annotations

from core.geometrie import Point, Rect
from core.layout.drucklayout.ausgabe.rastergeometrie import _ellipse, _mal, _pt
import math


_TEIL = 4                                                                    # Teilzeilen je Pixelzeile
_ABDECKUNGEN: dict = {}                                                      # gemerkte Abdeckungen: (Umrisse, Füllregel, Ausschnitt) → Pixelzeilen
_abdeckung_zellen = 0
_ABDECKUNG_ZELLEN_MAX = 1_500_000                                            # Speichergrenze des Merkers (Pixelzellen insgesamt)
_ABDECKUNG_EINTRAG_MAX = 40_000                                              # größere Flächen (Hintergründe, Bilder) werden nicht gemerkt


class RasterFlaeche:
    # ---- Zustand ----
    """Pixelfläche des Rasterziels: Zeichenzustand, Ausschnitt und Füllen von Polygonen mit Abdeckung."""
    def push_state(self, opacity: float = 1.0, translate: Point | None = None, rotate: float = 0.0, clip: Rect | None = None,
                   antialias: bool | None = None, clip_ellipse: Rect | None = None, flip_h: bool = False, flip_v: bool = False) -> None:
        """Zeichenzustand sichern und Deckkraft, Verschiebung, Drehung, Ausschnitt, Spiegelung und Glättung setzen."""
        self._stapel.append((self._m, self._clip, self._deckkraft))
        if clip is not None:
            self._ausschnitt([(clip.x, clip.y), (clip.x + clip.width, clip.y), (clip.x + clip.width, clip.y + clip.height), (clip.x, clip.y + clip.height)], True)
        if clip_ellipse is not None:
            self._ausschnitt(_ellipse(clip_ellipse.x + clip_ellipse.width / 2, clip_ellipse.y + clip_ellipse.height / 2, clip_ellipse.width / 2, clip_ellipse.height / 2), False)
        self._deckkraft *= max(0.0, min(1.0, opacity))
        if translate is not None:
            self._m = _mal(self._m, (1.0, 0.0, 0.0, 1.0, translate.x, translate.y))
        if rotate:
            c, s = math.cos(math.radians(rotate)), math.sin(math.radians(rotate))
            self._m = _mal(self._m, (c, s, -s, c, 0.0, 0.0))
        if flip_h or flip_v:
            self._m = _mal(self._m, (-1.0 if flip_h else 1.0, 0.0, 0.0, -1.0 if flip_v else 1.0, 0.0, 0.0))

    def pop_state(self) -> None:
        """Zuletzt gesicherten Zeichenzustand wiederherstellen."""
        if self._stapel:
            self._m, self._clip, self._deckkraft = self._stapel.pop()

    def _ausschnitt(self, user_poly, ist_rechteck: bool) -> None:
        """Ausschnitt auf das Polygon einengen."""
        dev = [_pt(self._m, x, y) for x, y in user_poly]
        x0, y0, x1, y1, maske = self._clip
        achsen = abs(self._m[1]) < 1e-9 and abs(self._m[2]) < 1e-9 or abs(self._m[0]) < 1e-9 and abs(self._m[3]) < 1e-9
        xs, ys = [p[0] for p in dev], [p[1] for p in dev]
        if ist_rechteck and achsen:
            self._clip = (max(x0, round(min(xs))), max(y0, round(min(ys))), min(x1, round(max(xs))), min(y1, round(max(ys))), maske)
            return
        neu = bytearray(self.b * self.h)
        grenze = (max(x0, int(math.floor(min(xs)))), max(y0, int(math.floor(min(ys)))), min(x1, int(math.ceil(max(xs)))), min(y1, int(math.ceil(max(ys)))))
        for y, xa, cov in self._abdecken([dev], True, grenze):
            o = y * self.b + xa
            for i, c in enumerate(cov):
                if c > 0.004:
                    v = int(c * 255 + 0.5)
                    neu[o + i] = v * maske[o + i] // 255 if maske is not None else v
        self._clip = (grenze[0], grenze[1], max(grenze[0], grenze[2]), max(grenze[1], grenze[3]), neu)

    # ---- Abdeckung ----
    def _abdecken(self, polys, gerade: bool = True, grenze=None):
        """Pixelabdeckung der Polygone je Zeile berechnen."""
        cx0, cy0, cx1, cy1 = grenze if grenze is not None else self._clip[:4]
        kanten = []
        mnx = mny = 1e18
        mxx = mxy = -1e18
        for pts in polys:
            n = len(pts)
            if n < 3:
                continue
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                mnx, mxx = min(mnx, x0), max(mxx, x0)
                mny, mxy = min(mny, y0), max(mxy, y0)
                if y0 == y1:
                    continue
                if y0 < y1:
                    kanten.append((y0, y1, x0, (x1 - x0) / (y1 - y0), 1))
                else:
                    kanten.append((y1, y0, x1, (x0 - x1) / (y0 - y1), -1))
        if not kanten:
            return
        ya, ye = max(cy0, int(math.floor(mny))), min(cy1, int(math.ceil(mxy)))
        xa, xe = max(cx0, int(math.floor(mnx))), min(cx1, int(math.ceil(mxx)))
        if ya >= ye or xa >= xe:
            return
        kanten.sort()
        breite, nk, nxt, aktiv = xe - xa, len(kanten), 0, []
        gew = 1.0 / _TEIL
        for y in range(ya, ye):
            while nxt < nk and kanten[nxt][0] < y + 1:
                aktiv.append(kanten[nxt])
                nxt += 1
            aktiv = [k for k in aktiv if k[1] > y]
            if not aktiv:
                continue
            zeile, diff = [0.0] * (breite + 2), [0.0] * (breite + 3)
            for s in range(_TEIL):
                sy = y + (s + 0.5) / _TEIL
                kreuz = [(kx + steig * (sy - ky0), r) for ky0, ky1, kx, steig, r in aktiv if ky0 <= sy < ky1]
                if len(kreuz) < 2:
                    continue
                kreuz.sort()
                wind = 0
                for j in range(len(kreuz) - 1):
                    wind += kreuz[j][1]
                    if (wind & 1) if gerade else (wind != 0):
                        a, b = kreuz[j][0] - xa, kreuz[j + 1][0] - xa
                        a, b = (0.0 if a < 0 else a), (float(breite) if b > breite else b)
                        if b <= a:
                            continue
                        ia, ib = int(a), int(b)
                        if ia == ib:
                            zeile[ia] += (b - a) * gew
                        else:
                            zeile[ia] += (ia + 1 - a) * gew
                            zeile[ib] += (b - ib) * gew
                            diff[ia + 1] += gew
                            diff[ib] -= gew
            lauf, cov = 0.0, [0.0] * breite
            for i in range(breite):
                lauf += diff[i]
                v = zeile[i] + lauf
                cov[i] = 1.0 if v > 1.0 else (v if v > 0.0 else 0.0)
            yield y, xa, cov

    def _zeile(self, y: int, x0: int, cov: list, farbe, shader) -> None:
        """Eine Pixelzeile mit Farbe oder Farbgeber und Abdeckung mischen."""
        px, breite, maske = self.px, self.b, self._clip[4]
        basis = (y * breite + x0)
        deck = self._deckkraft
        if shader is None:
            r, g, bl, a0 = farbe
            fa = a0 / 255.0 * deck
            if maske is None:                                              # häufigster Fall (Text ohne Ausschnittsmaske, einfarbig): schmale Schleife, gleiches Ergebnis
                for i, c in enumerate(cov):
                    if c <= 0.004:
                        continue
                    a = c * fa
                    if a <= 0.004:
                        continue
                    o = (basis + i) * 4
                    if a >= 0.996:
                        px[o], px[o + 1], px[o + 2], px[o + 3] = r, g, bl, 255
                    elif px[o + 3] == 255:
                        px[o] = int(px[o] + (r - px[o]) * a + 0.5)
                        px[o + 1] = int(px[o + 1] + (g - px[o + 1]) * a + 0.5)
                        px[o + 2] = int(px[o + 2] + (bl - px[o + 2]) * a + 0.5)
                    else:
                        da = px[o + 3]
                        ra = a + da / 255.0 * (1.0 - a)
                        if ra > 0:
                            for k, v in enumerate((r, g, bl)):
                                px[o + k] = int((v * a + px[o + k] * da / 255.0 * (1.0 - a)) / ra + 0.5)
                        px[o + 3] = int(ra * 255 + 0.5)
                return
        for i, c in enumerate(cov):
            if c <= 0.004:
                continue
            if maske is not None:
                c = c * maske[basis + i] / 255.0
                if c <= 0.004:
                    continue
            if shader is not None:
                r, g, bl, a0 = shader(x0 + i + 0.5, y + 0.5)
                a = c * a0 / 255.0 * deck
            else:
                a = c * fa
            if a <= 0.004:
                continue
            o = (basis + i) * 4
            if a >= 0.996:
                px[o], px[o + 1], px[o + 2], px[o + 3] = r, g, bl, 255
            else:
                da = px[o + 3]
                if da == 255:
                    px[o] = int(px[o] + (r - px[o]) * a + 0.5)
                    px[o + 1] = int(px[o + 1] + (g - px[o + 1]) * a + 0.5)
                    px[o + 2] = int(px[o + 2] + (bl - px[o + 2]) * a + 0.5)
                else:
                    ra = a + da / 255.0 * (1.0 - a)
                    if ra > 0:
                        for k, v in enumerate((r, g, bl)):
                            px[o + k] = int((v * a + px[o + k] * da / 255.0 * (1.0 - a)) / ra + 0.5)
                    px[o + 3] = int(ra * 255 + 0.5)

    def _fuellen(self, polys, gerade: bool, farbe=None, shader=None) -> None:
        """Polygone füllen; berechnete Abdeckungen werden gemerkt."""
        schluessel = (tuple(tuple(p) for p in polys), gerade, self._clip[:4])
        zeilen = _ABDECKUNGEN.get(schluessel)
        if zeilen is None:                                                   # gleiche Umrisse an gleicher Stelle (unveränderter Text) nicht noch einmal abtasten
            zeilen = list(self._abdecken(polys, gerade))
            zellen = sum(len(c) for _y, _x, c in zeilen)
            if zellen <= _ABDECKUNG_EINTRAG_MAX:
                global _abdeckung_zellen
                while _ABDECKUNGEN and _abdeckung_zellen + zellen > _ABDECKUNG_ZELLEN_MAX:
                    _abdeckung_zellen -= sum(len(c) for _y, _x, c in _ABDECKUNGEN.pop(next(iter(_ABDECKUNGEN))))
                _ABDECKUNGEN[schluessel] = zeilen
                _abdeckung_zellen += zellen
        for y, xa, cov in zeilen:
            self._zeile(y, xa, cov, farbe, shader)
