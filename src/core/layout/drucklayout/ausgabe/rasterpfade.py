"""Rasterzeichenfläche, Teil Pfade: Pfade flach machen und füllen, Rechteck, Ellipse, Linie, Schatten, Text, Strichgeometrie, Muster und Verläufe."""
from __future__ import annotations

from core.textsatz import FontSpec
from core.layout.drucklayout.ausgabe.backend import ImageFill, LinearGradient, PatternFill, RadialGradient, Style, TextureFill
from core.geometrie import Point, Rect
from core.layout.drucklayout.ausgabe.rastergeometrie import _ellipse, _flaeche, _invers, _kreis, _pt
from core.layout.drucklayout.ausgabe.fuellmuster import kachel_von
import math


_FLACH: dict = {}                                                           # (Pfadliste, Matrix) → flachgemachte Umrisse; die Pfadliste bleibt darin gehalten, damit ihre Kennung gültig ist
_FLACH_MAX = 6000
_STRICH = {"dot": (1, 1), "dash": (4, 2), "dashdot": (4, 2, 1, 2), "dashdotdot": (4, 2, 1, 2, 1, 2)}


class RasterPfade:
    # ---- Pfade ----
    """Pfad-, Rechteck-, Ellipsen- und Linienzeichnen für das Rasterziel (Glättung, Füllung, Strich, Strichelung)."""
    def _flach(self, ops: list) -> list:
        """Pfadbefehle in Linienzüge umwandeln; Kurven werden entsprechend dem Maßstab unterteilt."""
        sc = math.sqrt(abs(self._m[0] * self._m[3] - self._m[1] * self._m[2])) or 1.0
        teile, akt, ax, ay = [], None, 0.0, 0.0

        def neu(punkt):
            """Neuen Teilpfad am Punkt beginnen."""
            nonlocal akt
            akt = [punkt]
            teile.append([akt, False])

        for op in ops:
            k = op[0]
            if k == "M":
                neu((op[1], op[2]))
                ax, ay = op[1], op[2]
            elif k == "L" and akt is not None:
                akt.append((op[1], op[2]))
                ax, ay = op[1], op[2]
            elif k == "Q" and akt is not None:
                laenge = (math.hypot(op[1] - ax, op[2] - ay) + math.hypot(op[3] - op[1], op[4] - op[2])) * sc
                n = max(2, min(40, int(laenge / 4) + 2))
                for t in range(1, n + 1):
                    u = t / n
                    akt.append(((1 - u) ** 2 * ax + 2 * (1 - u) * u * op[1] + u * u * op[3], (1 - u) ** 2 * ay + 2 * (1 - u) * u * op[2] + u * u * op[4]))
                ax, ay = op[3], op[4]
            elif k == "C" and akt is not None:
                laenge = (math.hypot(op[1] - ax, op[2] - ay) + math.hypot(op[3] - op[1], op[4] - op[2]) + math.hypot(op[5] - op[3], op[6] - op[4])) * sc
                n = max(2, min(48, int(laenge / 4) + 2))
                for t in range(1, n + 1):
                    u = t / n
                    v = 1 - u
                    akt.append((v ** 3 * ax + 3 * v * v * u * op[1] + 3 * v * u * u * op[3] + u ** 3 * op[5], v ** 3 * ay + 3 * v * v * u * op[2] + 3 * v * u * u * op[4] + u ** 3 * op[6]))
                ax, ay = op[5], op[6]
            elif k == "Z" and akt is not None:
                teile[-1][1] = True
                ax, ay = akt[0]
                neu((ax, ay))
            elif k == "E":
                teile.append([_ellipse(op[1], op[2], op[3], op[4], max(24, min(96, int(max(op[3], op[4]) * sc / 2)))), True])
                akt = None
            elif k == "R":
                teile.append([[(op[1], op[2]), (op[1] + op[3], op[2]), (op[1] + op[3], op[2] + op[4]), (op[1], op[2] + op[4])], True])
                akt = None
        return teile

    def _paint(self, teile: list, style: Style, rechteck: bool = False, gerade: bool = True) -> None:
        """Linienzüge nach dem Stil füllen und mit Strich zeichnen."""
        fuell, linie = bool(style.filled), style.width > 0
        if fuell:
            polys = [[_pt(self._m, x, y) for x, y in pts] for pts, _g in teile if len(pts) >= 3]
            f = style.fill
            if isinstance(f, (LinearGradient, RadialGradient)):
                self._fuellen(polys, gerade, shader=self._verlauf(f))
            elif isinstance(f, ImageFill):
                xs = [p[0] for pts, _g in teile for p in pts]
                ys = [p[1] for pts, _g in teile for p in pts]
                if xs:
                    self._bild_fuellen(f.data, Rect(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)), polys, gerade)
            elif isinstance(f, (PatternFill, TextureFill)):
                self._fuellen(polys, gerade, shader=self._kachel_shader(f))
            else:
                self._fuellen(polys, gerade, farbe=style.color)
        if linie:
            muster = _STRICH.get(style.dash) if isinstance(style.dash, str) else (style.dash if isinstance(style.dash, tuple) else (_STRICH["dash"] if style.dashed else None))
            polys = [[_pt(self._m, x, y) for x, y in p] for p in self._strich(teile, style.width, style.cap, style.join, muster)]
            self._fuellen(polys, False, farbe=style.outline or style.color)

    def draw_path(self, ops: list, style: Style, antialias: bool | None = True, union: bool = False) -> None:
        """Pfad zeichnen; das Ergebnis der Linienumwandlung wird für wiederholte Pfade gemerkt."""
        if ops:
            schluessel = (id(ops), self._m)
            gemerkt = _FLACH.get(schluessel)
            if gemerkt is None or gemerkt[0] is not ops:                    # derselbe (gemerkte) Textpfad unter derselben Matrix: nicht noch einmal flach machen
                if len(_FLACH) >= _FLACH_MAX:
                    _FLACH.pop(next(iter(_FLACH)))
                gemerkt = _FLACH[schluessel] = (ops, self._flach(ops))
            self._paint(gemerkt[1], style, gerade=not union)

    def draw_rect(self, rect: Rect, style: Style) -> None:
        """Rechteck zeichnen; achsenparallele Füllungen laufen auf einem schnellen Weg."""
        m, x, y, w, h = self._m, rect.x, rect.y, rect.width, rect.height
        a = style.color[3] / 255.0 * self._deckkraft
        if (style.filled and style.width <= 0 and style.fill is None and abs(m[1]) < 1e-9 and abs(m[2]) < 1e-9 and self._clip[4] is None and a >= 0.004 and w > 0 and h > 0):
            ax, ay = _pt(m, x, y)
            bx, by = _pt(m, x + w, y + h)
            x0, x1, y0, y1 = min(ax, bx), max(ax, bx), min(ay, by), max(ay, by)
            cx0, cy0, cx1, cy1 = self._clip[:4]
            ix0, ix1, iy0, iy1 = max(cx0, int(math.ceil(x0))), min(cx1, int(math.floor(x1))), max(cy0, int(math.ceil(y0))), min(cy1, int(math.floor(y1)))
            if ix1 > ix0 and iy1 > iy0:
                deckend = a >= 0.996
                zeile = bytes((style.color[0], style.color[1], style.color[2], 255 if deckend else round(a * 255))) * (ix1 - ix0)
                leer = bytes(len(zeile))
                for yy in range(iy0, iy1):
                    o = (yy * self.b + ix0) * 4
                    if deckend or self.px[o:o + len(zeile)] == leer:           # deckend oder auf durchsichtigem Grund: Zeile am Stück setzen
                        self.px[o:o + len(zeile)] = zeile
                    else:
                        self._zeile(yy, ix0, [1.0] * (ix1 - ix0), style.color, None)
                farbe = style.color
                for (sx0, sy0, sx1, sy1) in ((x0, y0, x1, iy0), (x0, iy1, x1, y1), (x0, iy0, ix0, iy1), (ix1, iy0, x1, iy1)):
                    if sx1 > sx0 and sy1 > sy0:
                        self._fuellen([[(sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)]], True, farbe=farbe)
                return
        self._paint([[[(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True]], style)

    def draw_ellipse(self, center: Point, rx: float, ry: float, style: Style) -> None:
        """Ellipse mit der Stützpunktzahl nach ihrer Größe zeichnen."""
        self._paint([[_ellipse(center.x, center.y, rx, ry, max(24, min(96, int(max(rx, ry) * math.sqrt(abs(self._m[0] * self._m[3])) / 2)))), True]], style)

    def draw_line(self, start: Point, end: Point, style: Style) -> None:
        """Linie zwischen zwei Punkten zeichnen."""
        self._paint([[[(start.x, start.y), (end.x, end.y)], False]], Style(color=style.color, width=style.width, filled=False, dashed=style.dashed, dash=style.dash,
                                                                          cap=style.cap, join=style.join, outline=style.outline))

    def draw_shadow(self, ops: list, color: tuple, blur: float, dx: float, dy: float) -> None:
        """Schatten: die Abdeckung der Form, um (dx, dy) versetzt und mit Radius ``blur`` (Bildpunkte) weichgezeichnet (dreimal Kastenfilter ≈ Gauß)."""
        teile = self._flach(ops)
        polys = [[_pt(self._m, x + dx, y + dy) for x, y in pts] for pts, _g in teile if len(pts) >= 3]
        if not polys:
            return
        sc = math.sqrt(abs(self._m[0] * self._m[3] - self._m[1] * self._m[2])) or 1.0
        r = int(round(blur * sc / 2.0))
        if r < 1:
            self._fuellen(polys, True, farbe=color)
            return
        xs = [p[0] for poly in polys for p in poly]
        ys = [p[1] for poly in polys for p in poly]
        cx0, cy0, cx1, cy1 = self._clip[:4]
        pad = 3 * r + 2
        x0, y0 = max(cx0 - pad, int(math.floor(min(xs))) - pad), max(cy0 - pad, int(math.floor(min(ys))) - pad)
        x1, y1 = min(cx1 + pad, int(math.ceil(max(xs))) + pad), min(cy1 + pad, int(math.ceil(max(ys))) + pad)
        w, h = x1 - x0, y1 - y0
        if w <= 0 or h <= 0 or w * h > 16_000_000:
            return
        gitter = [[0.0] * w for _ in range(h)]
        for y, xa, cov in self._abdecken(polys, True, (x0, y0, x1, y1)):
            zeile = gitter[y - y0]
            for i, c in enumerate(cov):
                if c > 0:
                    zeile[xa - x0 + i] = c
        for _ in range(3):
            for y in range(h):                                                          # waagerecht: gleitende Summe
                z, neu, summe = gitter[y], [0.0] * w, 0.0
                n = 2 * r + 1
                for x in range(min(r, w)):
                    summe += z[x]
                for x in range(w):
                    if x + r < w:
                        summe += z[x + r]
                    if x - r - 1 >= 0:
                        summe -= z[x - r - 1]
                    neu[x] = summe / n
                gitter[y] = neu
            for x in range(w):                                                          # senkrecht
                summe, n = 0.0, 2 * r + 1
                spalte = [gitter[y][x] for y in range(h)]
                for y in range(min(r, h)):
                    summe += spalte[y]
                for y in range(h):
                    if y + r < h:
                        summe += spalte[y + r]
                    if y - r - 1 >= 0:
                        summe -= spalte[y - r - 1]
                    gitter[y][x] = summe / n
        for y in range(max(y0, cy0), min(y1, cy1)):
            a, b = max(x0, cx0), min(x1, cx1)
            if b > a:
                self._zeile(y, a, gitter[y - y0][a - x0:b - x0], color, None)

    def draw_text(self, text: str, position: Point, font, style: Style) -> None:
        """Waagerechter Text wird in Gerätegröße gerastert (scharf, Grundlinie auf ganzer Pixelzeile); gedrehter oder gespiegelter Text füllt die Glyphenpfade."""
        if not text or not isinstance(font, FontSpec):
            return
        m = self._m
        if abs(m[1]) < 1e-9 and abs(m[2]) < 1e-9 and m[0] > 1e-9 and abs(m[0] - m[3]) < 1e-9 * m[0] and hasattr(self.engine, "text_deckung"):
            x, y = m[0] * position.x + m[4], m[3] * position.y + m[5]
            for gx, gy, b, h, zeilen in self.engine.text_deckung(text, font, x, y, m[0]):
                cx0, cy0, cx1, cy1 = self._clip[:4]
                for r in range(max(0, cy0 - gy), min(h, cy1 - gy)):
                    a0, a1 = max(0, cx0 - gx), min(b, cx1 - gx)
                    if a1 > a0:
                        self._zeile(gy + r, gx + a0, [v / 255.0 for v in zeilen[r * b + a0:r * b + a1]], style.color, None)
            return
        self.draw_path(self.engine.glyphen_pfad(text, font, position.x, position.y), Style(color=style.color, width=0, filled=True), True, True)

    # ---- Strichgeometrie ----
    def _strich(self, teile: list, breite: float, kappe: str, ecke: str, muster) -> list:
        """Linienzüge zu Strichpolygonen der Breite ``breite`` mit Kappen, Ecken und optionaler Strichelung umrechnen."""
        hw = breite / 2.0
        aus = []
        for pts, geschl in teile:
            p = [pts[0]] if pts else []
            for q in pts[1:]:
                if abs(q[0] - p[-1][0]) > 1e-9 or abs(q[1] - p[-1][1]) > 1e-9:
                    p.append(q)
            if len(p) < 2:
                continue
            if geschl and (abs(p[0][0] - p[-1][0]) > 1e-9 or abs(p[0][1] - p[-1][1]) > 1e-9):
                p.append(p[0])
            stuecke = self._gestrichelt(p, [m * breite for m in muster], geschl) if muster else [(p, geschl)]
            for sp, sg in stuecke:
                aus += self._linie(sp, hw, kappe, ecke, sg)
        return aus

    @staticmethod
    def _gestrichelt(pts: list, muster: list, geschlossen: bool) -> list:
        """Linienzug nach dem Strichmuster in einzelne Stücke teilen."""
        aus, i, rest, an = [], 0, muster[0], True
        akt = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            laenge = math.hypot(b[0] - a[0], b[1] - a[1])
            if laenge == 0:
                continue
            pos = 0.0
            while laenge - pos > rest:
                pos += rest
                punkt = (a[0] + (b[0] - a[0]) * pos / laenge, a[1] + (b[1] - a[1]) * pos / laenge)
                if an:
                    akt.append(punkt)
                    aus.append((akt, False))
                    akt = []
                else:
                    akt = [punkt]
                an = not an
                i = (i + 1) % len(muster)
                rest = muster[i] or 1e-6
            rest -= laenge - pos
            if an:
                akt.append(b)
        if an and len(akt) > 1:
            aus.append((akt, False))
        return aus

    @staticmethod
    def _linie(pts: list, hw: float, kappe: str, ecke: str, geschlossen: bool) -> list:
        """Strichpolygone für einen Linienzug mit Kappen und Ecken berechnen."""
        polys = []
        n = len(pts) - 1
        richt = []
        for a, b in zip(pts, pts[1:]):
            l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            richt.append(((b[0] - a[0]) / l, (b[1] - a[1]) / l))

        def ccw(poly):
            """Polygon gegen den Uhrzeigersinn ausrichten."""
            return poly if _flaeche(poly) >= 0 else poly[::-1]

        for i in range(n):
            a, b = pts[i], pts[i + 1]
            dx, dy = richt[i]
            if not geschlossen and kappe == "square":
                if i == 0:
                    a = (a[0] - dx * hw, a[1] - dy * hw)
                if i == n - 1:
                    b = (b[0] + dx * hw, b[1] + dy * hw)
            nx, ny = -dy * hw, dx * hw
            polys.append(ccw([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)]))
        if not geschlossen and kappe == "round":
            polys.append(ccw(_kreis(pts[0][0], pts[0][1], hw)))
            polys.append(ccw(_kreis(pts[-1][0], pts[-1][1], hw)))
        verbindungen = list(range(1, n)) + ([0] if geschlossen and n > 1 else [])
        for i in verbindungen:
            v = pts[i]
            d1, d2 = richt[i - 1], richt[i]
            if ecke == "round":
                polys.append(ccw(_kreis(v[0], v[1], hw)))
                continue
            kreuz = d1[0] * d2[1] - d1[1] * d2[0]
            if abs(kreuz) < 1e-9:
                continue
            vz = -1.0 if kreuz > 0 else 1.0
            n1, n2 = (-d1[1] * hw * vz, d1[0] * hw * vz), (-d2[1] * hw * vz, d2[0] * hw * vz)
            a, c = (v[0] + n1[0], v[1] + n1[1]), (v[0] + n2[0], v[1] + n2[1])
            punkt = d1[0] * d2[0] + d1[1] * d2[1]
            if ecke == "miter" and 1 + punkt > 1e-9 and math.sqrt(2.0 / (1 + punkt)) <= 2.0:
                spitze = (v[0] + (n1[0] + n2[0]) / (1 + punkt), v[1] + (n1[1] + n2[1]) / (1 + punkt))
                polys.append(ccw([v, a, spitze, c]))
            else:
                polys.append(ccw([v, a, c]))
        return polys

    # ---- Muster und Texturen ----
    def _kachel_shader(self, fuellung):
        """Farbe je Ausgabepixel aus der Kachel; die Kachel liegt im Benutzerkoordinatensystem (sie folgt Drehung und Zoom der Zeichenfläche)."""
        tw, th, kachel = kachel_von(fuellung)
        inv = _invers(self._m)
        if inv is None:
            return lambda x, y: kachel[0]

        def schatten(x, y):
            """Farbe der Kachel am Punkt (x, y), die Kachel wiederholt sich."""
            ux, uy = _pt(inv, x, y)
            return kachel[(int(math.floor(uy)) % th) * tw + int(math.floor(ux)) % tw]
        return schatten

    # ---- Verläufe ----
    def _verlauf(self, f):
        """Verlaufsfüllung als Farbtabelle mit 256 Stufen aufbauen und den passenden Farbgeber liefern."""
        stops = sorted(f.stops, key=lambda s: s[0]) or [(0.0, (0, 0, 0, 255)), (1.0, (255, 255, 255, 255))]
        tabelle = []
        for k in range(256):
            t = k / 255.0
            if t <= stops[0][0]:
                tabelle.append(tuple(stops[0][1]))
            elif t >= stops[-1][0]:
                tabelle.append(tuple(stops[-1][1]))
            else:
                for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
                    if p0 <= t <= p1:
                        u = (t - p0) / ((p1 - p0) or 1.0)
                        tabelle.append(tuple(int(c0[i] + (c1[i] - c0[i]) * u + 0.5) for i in range(4)))
                        break
        inv = _invers(self._m)
        if inv is None:
            return lambda x, y: tabelle[0]
        if isinstance(f, LinearGradient):
            ex, ey = f.end.x - f.start.x, f.end.y - f.start.y
            q = (ex * ex + ey * ey) or 1.0

            def schatten(x, y):
                """Farbe des linearen Verlaufs am Punkt (x, y)."""
                ux, uy = _pt(inv, x, y)
                t = ((ux - f.start.x) * ex + (uy - f.start.y) * ey) / q
                return tabelle[int(255 * (0.0 if t < 0 else 1.0 if t > 1 else t))]
        else:
            def schatten(x, y):
                """Farbe des runden Verlaufs am Punkt (x, y)."""
                ux, uy = _pt(inv, x, y)
                t = math.hypot(ux - f.center.x, uy - f.center.y) / (f.radius or 1.0)
                return tabelle[int(255 * (1.0 if t > 1 else t))]
        return schatten
