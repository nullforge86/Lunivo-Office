"""Abtastung eines Bildes beim Füllen: liefert zu einem Bild und seiner Abbildung die Farbfunktion je Gerätepixel (``shader(x, y) -> RGBA``).

Drei Wege, je nach Verkleinerung und Glättung: nächster Nachbar, bilinear mit einer Abtastung, mehrere Abtastungen je Pixel. Ohne Qt."""
from __future__ import annotations

import math
from core.layout.drucklayout.ausgabe.rastergeometrie import _pt


def abtastpunkte(schritt: float) -> list:
    """Versätze der Abtastungen je Pixel in Bildpixeln: eine, vier oder neun, je nach Verkleinerung ``schritt``."""
    taps = [(0.0, 0.0)] if schritt < 1.6 else ([(-0.25, -0.25), (0.25, -0.25), (-0.25, 0.25), (0.25, 0.25)] if schritt < 3.0 else [((a_ - 1) / 3.0, (b_ - 1) / 3.0) for a_ in range(3) for b_ in range(3)])
    return [(tx * schritt, ty * schritt) for tx, ty in taps]


def naechster_nachbar(bild: tuple, inv: tuple, quelle: tuple, tap: tuple, weiss: float):
    """Schnellpfad: eine Abtastung, nächster Nachbar (kein Funktionsaufruf je Pixel)."""
    bw, bh, daten = bild
    u0, v0, du, dv = quelle
    ia, ib, ic, id_, ie, if_ = inv
    fa, fb = du * bw, dv * bh
    ox, oy = u0 * bw - 0.5 + tap[0] + 0.5, v0 * bh - 0.5 + tap[1] + 0.5
    bw1, bh1 = bw - 1, bh - 1

    def schnell(x, y):
        """Pixel am Zielpunkt als nächster Nachbar der Quelle."""
        u = ia * x + ic * y + ie
        v = ib * x + id_ * y + if_
        u = 0.0 if u < 0.0 else 1.0 if u > 1.0 else u
        v = 0.0 if v < 0.0 else 1.0 if v > 1.0 else v
        qx, qy = int(u * fa + ox), int(v * fb + oy)
        o = ((0 if qy < 0 else bh1 if qy > bh1 else qy) * bw + (0 if qx < 0 else bw1 if qx > bw1 else qx)) * 4
        pa = daten[o + 3]
        if pa == 0:
            return (0, 0, 0, 0)
        if weiss:
            return (int(daten[o] + (255 - daten[o]) * weiss + 0.5), int(daten[o + 1] + (255 - daten[o + 1]) * weiss + 0.5),
                    int(daten[o + 2] + (255 - daten[o + 2]) * weiss + 0.5), pa)
        return (daten[o], daten[o + 1], daten[o + 2], pa)
    return schnell


def bilinear_einfach(bild: tuple, inv: tuple, quelle: tuple, tap: tuple, weiss: float):
    """Schnellpfad: bilinear, eine Abtastung."""
    bw, bh, daten = bild
    u0, v0, du, dv = quelle
    ia, ib, ic, id_, ie, if_ = inv
    fa, fb = du * bw, dv * bh
    ox, oy = u0 * bw - 0.5 + tap[0], v0 * bh - 0.5 + tap[1]
    bw1, bh1 = bw - 1, bh - 1

    def bilinear(x, y):
        """Pixel am Zielpunkt bilinear aus den vier Nachbarn der Quelle."""
        u = ia * x + ic * y + ie
        v = ib * x + id_ * y + if_
        u = 0.0 if u < 0.0 else 1.0 if u > 1.0 else u
        v = 0.0 if v < 0.0 else 1.0 if v > 1.0 else v
        fx, fy = u * fa + ox, v * fb + oy
        ix, iy = int(fx) if fx >= 0 else int(fx) - 1, int(fy) if fy >= 0 else int(fy) - 1
        wx, wy = fx - ix, fy - iy
        x0_, x1_ = (0 if ix < 0 else bw1 if ix > bw1 else ix), (0 if ix + 1 < 0 else bw1 if ix + 1 > bw1 else ix + 1)
        y0_, y1_ = (0 if iy < 0 else bh1 if iy > bh1 else iy) * bw, (0 if iy + 1 < 0 else bh1 if iy + 1 > bh1 else iy + 1) * bw
        r = g = b_ = al = 0.0
        for o, wgt in (((y0_ + x0_) * 4, (1 - wx) * (1 - wy)), ((y0_ + x1_) * 4, wx * (1 - wy)), ((y1_ + x0_) * 4, (1 - wx) * wy), ((y1_ + x1_) * 4, wx * wy)):
            pa = daten[o + 3] * wgt
            r += daten[o] * pa
            g += daten[o + 1] * pa
            b_ += daten[o + 2] * pa
            al += pa
        if al <= 0:
            return (0, 0, 0, 0)
        r, g, b_ = r / al, g / al, b_ / al
        if weiss:
            r, g, b_ = r + (255 - r) * weiss, g + (255 - g) * weiss, b_ + (255 - b_) * weiss
        return (int(r + 0.5), int(g + 0.5), int(b_ + 0.5), int(al + 0.5))
    return bilinear


def mehrfach(bild: tuple, inv: tuple, quelle: tuple, taps: list, weiss: float, glatt: bool):
    """Allgemeiner Weg: mehrere Abtastungen je Pixel; ``glatt``: jede Abtastung bilinear, sonst nächster Nachbar."""
    bw, bh, daten = bild
    u0, v0, du, dv = quelle

    def abtasten(x, y):
        """Pixel am Zielpunkt aus mehreren Abtastpunkten gemittelt."""
        u, v = _pt(inv, x, y)
        r = g = b_ = al = 0.0
        for tx, ty in taps:
            fx = (u0 + min(1.0, max(0.0, u)) * du) * bw - 0.5 + tx
            fy = (v0 + min(1.0, max(0.0, v)) * dv) * bh - 0.5 + ty
            if glatt:
                ix, iy = int(math.floor(fx)), int(math.floor(fy))
                ax_, ay_ = fx - ix, fy - iy
                for (qx, qy, wgt) in ((ix, iy, (1 - ax_) * (1 - ay_)), (ix + 1, iy, ax_ * (1 - ay_)), (ix, iy + 1, (1 - ax_) * ay_), (ix + 1, iy + 1, ax_ * ay_)):
                    o = (min(bh - 1, max(0, qy)) * bw + min(bw - 1, max(0, qx))) * 4
                    pa = daten[o + 3] * wgt
                    r += daten[o] * pa
                    g += daten[o + 1] * pa
                    b_ += daten[o + 2] * pa
                    al += pa
            else:
                o = (min(bh - 1, max(0, int(fy + 0.5))) * bw + min(bw - 1, max(0, int(fx + 0.5)))) * 4
                pa = daten[o + 3]
                r += daten[o] * pa
                g += daten[o + 1] * pa
                b_ += daten[o + 2] * pa
                al += pa
        if al <= 0:
            return (0, 0, 0, 0)
        n = len(taps)
        out = (r / al, g / al, b_ / al, al / n)
        if weiss:
            out = (out[0] + (255 - out[0]) * weiss, out[1] + (255 - out[1]) * weiss, out[2] + (255 - out[2]) * weiss, out[3])
        return (int(out[0] + 0.5), int(out[1] + 0.5), int(out[2] + 0.5), int(out[3] + 0.5))
    return abtasten
