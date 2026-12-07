"""Rechenhelfer der Rasterzeichenfläche: Punkt durch die Matrix, Matrizen verketten und umkehren, Flächeninhalt, Kreis und Ellipse als Vieleck."""
from __future__ import annotations

import math


def _pt(m, x, y):
    """Punkt mit der Matrix transformieren."""
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def _mal(m, a):
    """Matrix ``m`` nach ``a`` angewendet (zuerst ``a``, dann ``m``)."""
    return (m[0] * a[0] + m[2] * a[1], m[1] * a[0] + m[3] * a[1], m[0] * a[2] + m[2] * a[3], m[1] * a[2] + m[3] * a[3],
            m[0] * a[4] + m[2] * a[5] + m[4], m[1] * a[4] + m[3] * a[5] + m[5])


def _invers(m):
    """Umkehrmatrix; ``None``, wenn die Matrix nicht umkehrbar ist."""
    det = m[0] * m[3] - m[1] * m[2]
    if abs(det) < 1e-12:
        return None
    a, b, c, d = m[3] / det, -m[1] / det, -m[2] / det, m[0] / det
    return (a, b, c, d, -(a * m[4] + c * m[5]), -(b * m[4] + d * m[5]))


def _flaeche(poly) -> float:
    """Vorzeichenbehaftete Fläche eines Polygons."""
    return sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly))) / 2.0


def _kreis(cx: float, cy: float, r: float, n: int = 16):
    """Kreis als Vieleck mit ``n`` Ecken."""
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def _ellipse(cx: float, cy: float, rx: float, ry: float, n: int = 48):
    """Ellipse als Vieleck mit ``n`` Ecken."""
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
