"""Der Formenkatalog (Einfügen ▸ Formen): jede Form als Umriss aus Pfadanweisungen ``("M", x, y)``, ``("L", x, y)``, ``("C", x1, y1, x2, y2, x, y)``
und ``("Z",)`` im Rechteck, dazu die Parameter ihrer Anpassungsgriffe. Einzige Quelle der Geometrie: das Dokument zeichnet die Formen daraus, die
Oberfläche baut daraus ihre Vorschaubilder.

    katalog_pfad("Fünfeck", Rect(0, 0, 100, 80))        # → Anweisungen in Bildpunkten
    katalog_norm("Pfeil nach rechts", [0.4, 0.3])        # → Anweisungen von 0 bis 1 (freie Geometrie beim Speichern)

Parameter (``adj``) sind Anteile von Breite/Höhe; fehlt einer, gilt sein Standardwert, jeder wird auf seine Grenzen begrenzt. Linien
(``katalog_linie``) haben keine Füllung; bei vereinigten Formen (``katalog_vereinigt``) gilt die Vereinigung aller Teilpfade."""
from __future__ import annotations

import math

from core.geometrie.grundformen import FORMEN as _GRUNDFORMEN
from core.geometrie.rect import Rect

_K = 0.5522847498                                               # Bézier-Näherung des Viertelkreises
_BEZUG = 100.0                                                  # Rechteck, in dem der Umriss für ``katalog_norm`` gerechnet wird
_BLASE_RADIUS = 14.0                                            # Eckenradius der Sprechblase in Bildpunkten


def _p(r: Rect, x: float, y: float) -> tuple[float, float]:
    """Punkt aus Anteilen des Rechtecks."""
    return r.x + x * r.width, r.y + y * r.height


def _zug(punkte: list, schliessen: bool = True) -> list:
    """Linienzug durch Punkte (Bildpunkte)."""
    return [("M", *punkte[0])] + [("L", *q) for q in punkte[1:]] + ([("Z",)] if schliessen else [])


def _poly(punkte, r: Rect) -> list:
    """Vieleck aus Anteilen (0…1) der Breite und Höhe."""
    return _zug([_p(r, x, y) for x, y in punkte])


def _ellipse(cx: float, cy: float, rx: float, ry: float, rueck: bool = False) -> list:
    """Ellipse aus vier Bögen; ``rueck``: gegen den Uhrzeigersinn (ein Loch in einer Fläche)."""
    k, s = _K, -1.0 if rueck else 1.0
    return [("M", cx + rx, cy), ("C", cx + rx, cy + s * k * ry, cx + k * rx, cy + s * ry, cx, cy + s * ry),
            ("C", cx - k * rx, cy + s * ry, cx - rx, cy + s * k * ry, cx - rx, cy),
            ("C", cx - rx, cy - s * k * ry, cx - k * rx, cy - s * ry, cx, cy - s * ry),
            ("C", cx + k * rx, cy - s * ry, cx + rx, cy - s * k * ry, cx + rx, cy), ("Z",)]


def _oval(r: Rect, rueck: bool = False) -> list:
    """Ellipse im Rechteck."""
    return _ellipse(r.x + r.width / 2, r.y + r.height / 2, r.width / 2, r.height / 2, rueck)


def _bogenpunkte(cx: float, cy: float, rx: float, ry: float, von: float, bis: float, n: int = 32) -> list:
    """Punkte auf der Ellipse von Winkel ``von`` bis ``bis`` (Bogenmaß, y nach unten)."""
    return [(cx + rx * math.cos(von + (bis - von) * i / n), cy + ry * math.sin(von + (bis - von) * i / n)) for i in range(n + 1)]


def _teil(r: Rect, x: float, y: float, b: float, h: float) -> Rect:
    """Teilrechteck aus Anteilen."""
    return Rect(r.x + x * r.width, r.y + y * r.height, b * r.width, h * r.height)


def _spitzen(ops: list, r: Rect, spitze, richtung: float) -> None:
    """Zwei Striche einer Pfeilspitze an ``spitze``, zurück gegen ``richtung`` (Bogenmaß)."""
    lg = min(r.width, r.height) * 0.18 + 4
    for d in (2.6, -2.6):
        ops += [("M", *spitze), ("L", spitze[0] + lg * math.cos(richtung + d), spitze[1] + lg * math.sin(richtung + d))]


# ---- Feste Formen: f(r, adj) → Anweisungen -------------------------------------------------------------------------------------------------
def _vieleck(n: int, drehung: float = -90):
    """Regelmäßiges Vieleck."""
    punkte = [(0.5 + 0.5 * math.cos(math.radians(drehung + i * 360 / n)), 0.5 + 0.5 * math.sin(math.radians(drehung + i * 360 / n))) for i in range(n)]
    return lambda r, a: _poly(punkte, r)


def _linie(*punkte, ende: bool = False, anfang: bool = False):
    """Linienzug als Form, auf Wunsch mit Pfeilspitzen."""
    def f(r: Rect, a) -> list:
        """Linienzug in das Rechteck legen."""
        pts = [_p(r, x, y) for x, y in punkte]
        ops = _zug(pts, schliessen=False)
        for spitze, davor, an in ((pts[-1], pts[-2], ende), (pts[0], pts[1], anfang)):
            if an:
                _spitzen(ops, r, spitze, math.atan2(spitze[1] - davor[1], spitze[0] - davor[0]))
        return ops
    return f


def _kurve(ende: bool = False, anfang: bool = False):
    """S-förmige Kurvenverbindung von links oben nach rechts unten (waagerechte Enden), auf Wunsch mit Pfeilspitzen."""
    def f(r: Rect, a) -> list:
        """Kurve in das Rechteck legen."""
        anf, end, mx = _p(r, 0, 0.15), _p(r, 1, 0.85), r.x + r.width / 2
        ops = [("M", *anf), ("C", mx, anf[1], mx, end[1], *end)]
        if ende:
            _spitzen(ops, r, end, 0.0)
        if anfang:
            _spitzen(ops, r, anf, math.pi)
        return ops
    return f


def _bogen(r: Rect, a) -> list:
    """Oberer Halbbogen von rechts nach links."""
    cx, cy, rx, ry, k = r.x + r.width / 2, r.y + r.height / 2, r.width / 2, r.height / 2, _K
    return [("M", cx + rx, cy), ("C", cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry), ("C", cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy)]


def _rechteck(r: Rect, a) -> list:
    """Rechteck."""
    return _poly([(0, 0), (1, 0), (1, 1), (0, 1)], r)


def _ellipse_form(r: Rect, a) -> list:
    """Ellipse."""
    return _oval(r)


def _zylinder(r: Rect, a) -> list:
    """Zylinder: Mantel mit Boden, dazu der vordere Rand des Deckels als offene Linie."""
    x, y, b, h, k = r.x, r.y, r.width, r.height, _K
    e = h * 0.18
    rx, ry, mx = b / 2, e / 2, x + b / 2
    return [("M", x, y + ry), ("C", x, y + ry - k * ry, mx - k * rx, y, mx, y), ("C", mx + k * rx, y, x + b, y + ry - k * ry, x + b, y + ry),
            ("L", x + b, y + h - ry), ("C", x + b, y + h - ry + k * ry, mx + k * rx, y + h, mx, y + h),
            ("C", mx - k * rx, y + h, x, y + h - ry + k * ry, x, y + h - ry), ("Z",),
            ("M", x, y + ry), ("C", x, y + ry + k * ry, mx - k * rx, y + e, mx, y + e), ("C", mx + k * rx, y + e, x + b, y + ry + k * ry, x + b, y + ry)]


def _herz(r: Rect, a) -> list:
    """Herz."""
    x, y, b, h = r.x, r.y, r.width, r.height
    return [("M", x + b / 2, y + h), ("C", x - b * 0.1, y + h * 0.55, x + b * 0.05, y - h * 0.1, x + b / 2, y + h * 0.25),
            ("C", x + b * 0.95, y - h * 0.1, x + b * 1.1, y + h * 0.55, x + b / 2, y + h), ("Z",)]


def _mond(r: Rect, a) -> list:
    """Mond: die Ellipse ohne die um 30 % nach rechts verschobene gleiche Ellipse."""
    cx, cy, rx, ry = r.x + r.width / 2, r.y + r.height / 2, r.width / 2, r.height / 2
    w = math.acos(0.3)                                          # Schnittpunkte bei der halben Verschiebung
    aussen = _bogenpunkte(cx, cy, rx, ry, -w, w - 2 * math.pi)
    innen = _bogenpunkte(cx + 0.6 * rx, cy, rx, ry, math.pi - w, math.pi + w)
    return _zug(aussen + innen[1:-1])


def _smiley(r: Rect, a) -> list:
    """Smiley: Gesicht, Augen als Löcher, Mund als Bogen."""
    w, h = r.width, r.height
    ops = _oval(r)
    for x in (0.33, 0.67):
        ops += _oval(Rect(r.x + w * x - w * 0.05, r.y + h * 0.3, w * 0.1, h * 0.12), rueck=True)
    p0, q, p2 = _p(r, 0.28, 0.62), _p(r, 0.5, 0.85), _p(r, 0.72, 0.62)
    c1 = (p0[0] + 2 / 3 * (q[0] - p0[0]), p0[1] + 2 / 3 * (q[1] - p0[1]))
    c2 = (p2[0] + 2 / 3 * (q[0] - p2[0]), p2[1] + 2 / 3 * (q[1] - p2[1]))
    return ops + [("M", *p0), ("C", *c1, *c2, *p2)]


def _wolke(r: Rect, a) -> list:
    """Wolke aus sich überlappenden Ellipsen (vereinigt gezeichnet)."""
    ops: list = []
    for x, y, d in ((0.1, 0.35, 0.4), (0.3, 0.15, 0.45), (0.55, 0.12, 0.4), (0.62, 0.35, 0.38), (0.35, 0.45, 0.45), (0.05, 0.5, 0.35)):
        ops += _oval(_teil(r, x, y, d, d))
    return ops


def _dokument(r: Rect, a) -> list:
    """Flussdiagramm: Dokument."""
    x, y, b, h = r.x, r.y, r.width, r.height
    return [("M", x, y), ("L", x + b, y), ("L", x + b, y + h * 0.82), ("C", x + b * 0.75, y + h * 0.7, x + b * 0.5, y + h * 1.05, x, y + h * 0.88), ("Z",)]


def _welle(r: Rect, a) -> list:
    """Welle."""
    x, y, b, h = r.x, r.y, r.width, r.height
    return [("M", x, y + h * 0.15), ("C", x + b * 0.35, y - h * 0.1, x + b * 0.65, y + h * 0.4, x + b, y + h * 0.15), ("L", x + b, y + h * 0.85),
            ("C", x + b * 0.65, y + h * 1.1, x + b * 0.35, y + h * 0.6, x, y + h * 0.85), ("Z",)]


def _fahne(r: Rect, a) -> list:
    """Fahne: Mast links, wehendes Tuch rechts."""
    x, y, b, h = r.x, r.y, r.width, r.height
    return [("M", x, y), ("L", x + b * 0.08, y), ("L", x + b * 0.08, y + h * 0.12), ("C", x + b * 0.35, y - h * 0.08, x + b * 0.6, y + h * 0.3, x + b, y + h * 0.1),
            ("L", x + b, y + h * 0.6), ("C", x + b * 0.6, y + h * 0.8, x + b * 0.35, y + h * 0.42, x + b * 0.08, y + h * 0.62),
            ("L", x + b * 0.08, y + h), ("L", x, y + h), ("Z",)]


def _legende(form):
    """Legendenform: Körper oben, Zipfel unten links (vereinigt gezeichnet)."""
    def f(r: Rect, a) -> list:
        """Legende in das Rechteck legen."""
        koerper = Rect(r.x, r.y, r.width, r.height * 0.75)
        unten = koerper.y + koerper.height - 2
        return form(koerper, a) + _zug([(r.x + r.width * 0.22, unten), (r.x + r.width * 0.4, unten), (r.x + r.width * 0.12, r.y + r.height)])
    return f


def _tropfen(r: Rect, a) -> list:
    """Kreis mit einer Ecke oben rechts (vereinigt gezeichnet)."""
    return _oval(r) + _poly([(0.5, 0), (1, 0), (1, 0.5), (0.5, 0.5)], r)


def _gleich(r: Rect, a) -> list:
    """Gleichheitszeichen."""
    return _poly([(0.1, 0.2), (0.9, 0.2), (0.9, 0.42), (0.1, 0.42)], r) + _poly([(0.1, 0.58), (0.9, 0.58), (0.9, 0.8), (0.1, 0.8)], r)


def _geteilt(r: Rect, a) -> list:
    """Geteilt-durch-Zeichen."""
    return _poly([(0.1, 0.4), (0.9, 0.4), (0.9, 0.6), (0.1, 0.6)], r) + _oval(_teil(r, 0.4, 0, 0.2, 0.2)) + _oval(_teil(r, 0.4, 0.8, 0.2, 0.2))


# ---- Anpassbare Formen: (f(r, adj), Standardwerte, Grenzen) -----------------------------------------------------------------------------------
def _rundrechteck(r: Rect, rr: float) -> list:
    """Rechteck mit Eckenradius ``rr`` (Bildpunkte, höchstens die halbe kürzere Seite)."""
    rr = min(rr, r.width / 2, r.height / 2)
    if rr <= 0:
        return _rechteck(r, ())
    x, y, b, h, k = r.x, r.y, r.width, r.height, rr * (1 - _K)
    return [("M", x + rr, y), ("L", x + b - rr, y), ("C", x + b - k, y, x + b, y + k, x + b, y + rr), ("L", x + b, y + h - rr),
            ("C", x + b, y + h - k, x + b - k, y + h, x + b - rr, y + h), ("L", x + rr, y + h), ("C", x + k, y + h, x, y + h - k, x, y + h - rr),
            ("L", x, y + rr), ("C", x, y + k, x + k, y, x + rr, y), ("Z",)]


def _sprechblase(r: Rect, a) -> list:
    """Sprechblase: abgerundeter Körper, Zipfel unten links (vereinigt gezeichnet)."""
    koerper = Rect(r.x, r.y, r.width, r.height * 0.78)
    unten = koerper.y + koerper.height - 1
    return _rundrechteck(koerper, _BLASE_RADIUS) + _zug([(r.x + r.width * 0.36, unten), (r.x + r.width * 0.12, r.y + r.height), (r.x + r.width * 0.2, unten)])


def _rund(standard: float) -> tuple:
    """[Radius] als Anteil der kürzeren Seite (0 … 0.5)."""
    return (lambda r, a: _rundrechteck(r, min(r.width, r.height) * a[0])), (standard,), ((0.0, 0.5),)


def _stern(zacken: int, innen: float) -> tuple:
    """[Spitzentiefe] = Innenradius als Anteil des Außenradius."""
    def f(r: Rect, a) -> list:
        """Stern."""
        pkt = []
        for i in range(zacken * 2):
            rad = 0.5 if i % 2 == 0 else 0.5 * a[0]
            w = math.radians(-90 + i * 180 / zacken)
            pkt.append((0.5 + rad * math.cos(w), 0.5 + rad * math.sin(w)))
        return _poly(pkt, r)
    return f, (innen,), ((0.05, 0.95),)


_RICHTUNG = {"rechts": lambda u, v: (u, v), "links": lambda u, v: (1 - u, v), "unten": lambda u, v: (v, u), "oben": lambda u, v: (v, 1 - u)}


def _pfeil(richtung: str, schaft: float, kopf: float) -> tuple:
    """[Schaft (Dicke als Anteil der Quermaße), Kopf (Länge als Anteil der Längsmaße)]; Längsachse u in Pfeilrichtung, Querachse v."""
    g = _RICHTUNG[richtung]

    def f(r: Rect, a) -> list:
        """Blockpfeil."""
        s, k = a
        u0 = 1 - k
        return _poly([g(0, 0.5 - s / 2), g(u0, 0.5 - s / 2), g(u0, 0), g(1, 0.5), g(u0, 1), g(u0, 0.5 + s / 2), g(0, 0.5 + s / 2)], r)
    return f, (schaft, kopf), ((0.05, 1.0), (0.05, 0.95))


def _doppelpfeil(waagrecht: bool, schaft: float, kopf: float) -> tuple:
    """[Schaft, Kopf (je Seite, Anteil der Längsmaße 0 … 0.5)]."""
    def g(u, v):
        """Koordinaten je nach Ausrichtung tauschen."""
        return (u, v) if waagrecht else (v, u)

    def f(r: Rect, a) -> list:
        """Doppelpfeil."""
        s, k = a
        return _poly([g(0, 0.5), g(k, 0), g(k, 0.5 - s / 2), g(1 - k, 0.5 - s / 2), g(1 - k, 0), g(1, 0.5), g(1 - k, 1), g(1 - k, 0.5 + s / 2),
                      g(k, 0.5 + s / 2), g(k, 1)], r)
    return f, (schaft, kopf), ((0.05, 1.0), (0.05, 0.5))


def _fuenfeckpfeil(kopf: float) -> tuple:
    """[Kopf] als Anteil der Breite."""
    return (lambda r, a: _poly([(0, 0), (1 - a[0], 0), (1, 0.5), (1 - a[0], 1), (0, 1)], r)), (kopf,), ((0.05, 0.95),)


def _kreuz(arm: float) -> tuple:
    """[Armdicke] als Anteil von Breite und Höhe."""
    def f(r: Rect, a) -> list:
        """Kreuz."""
        o, u = 0.5 - a[0] / 2, 0.5 + a[0] / 2
        return _poly([(o, 0), (u, 0), (u, o), (1, o), (1, u), (u, u), (u, 1), (o, 1), (o, u), (0, u), (0, o), (o, o)], r)
    return f, (arm,), ((0.05, 1.0),)


def _trapez(neigung: float) -> tuple:
    """[Neigung] = Versatz der kurzen Seite als Anteil der Breite (0 … 0.5)."""
    return (lambda r, a: _poly([(a[0], 0), (1 - a[0], 0), (1, 1), (0, 1)], r)), (neigung,), ((0.0, 0.5),)


def _parallelogramm(neigung: float) -> tuple:
    """[Neigung] als Anteil der Breite."""
    return (lambda r, a: _poly([(a[0], 0), (1, 0), (1 - a[0], 1), (0, 1)], r)), (neigung,), ((0.0, 0.9),)


def _dreieck(spitze: float) -> tuple:
    """[Lage der Spitze] als Anteil der Breite (0 … 1)."""
    return (lambda r, a: _poly([(a[0], 0), (1, 1), (0, 1)], r)), (spitze,), ((0.0, 1.0),)


def _ring(dicke: float) -> tuple:
    """[Dicke] des Rings als Anteil der kürzeren Seite (0.05 … 0.5)."""
    def f(r: Rect, a) -> list:
        """Ring: Ellipse mit Loch."""
        d = min(r.width, r.height) * a[0]
        return _oval(r) + _oval(Rect(r.x + d, r.y + d, r.width - 2 * d, r.height - 2 * d), rueck=True)
    return f, (dicke,), ((0.05, 0.5),)


def _fest(f) -> tuple:
    """Eine Form ohne Anpassungsgriffe."""
    return f, (), ()


_LINIEN = {"Linie": _fest(_linie((0, 0.5), (1, 0.5))), "Pfeil": _fest(_linie((0, 0.5), (1, 0.5), ende=True)),
           "Doppelpfeil": _fest(_linie((0, 0.5), (1, 0.5), ende=True, anfang=True)),
           "Gewinkelte Verbindung": _fest(_linie((0, 0.15), (0.5, 0.15), (0.5, 0.85), (1, 0.85))),
           "Gewinkelte Pfeilverbindung": _fest(_linie((0, 0.15), (0.5, 0.15), (0.5, 0.85), (1, 0.85), ende=True)),
           "Gewinkelte Doppelpfeilverbindung": _fest(_linie((0, 0.15), (0.5, 0.15), (0.5, 0.85), (1, 0.85), ende=True, anfang=True)),
           "Kurvenverbindung": _fest(_kurve()), "Kurvenpfeilverbindung": _fest(_kurve(ende=True)),
           "Kurvendoppelpfeilverbindung": _fest(_kurve(ende=True, anfang=True)), "Bogen": _fest(_bogen)}

_KATEGORIEN: tuple = (
    ("Linie", _LINIEN),
    ("Rechteck", {"Rechteck": _fest(_rechteck), "Abgerundetes Rechteck": _rund(0.18),
                  "Ecke abgeschnitten": _fest(lambda r, a: _poly([(0, 0), (0.78, 0), (1, 0.22), (1, 1), (0, 1)], r)),
                  "Zwei Ecken abgeschnitten": _fest(lambda r, a: _poly([(0.22, 0), (0.78, 0), (1, 0.22), (1, 1), (0, 1), (0, 0.22)], r)),
                  "Diagonale Ecken abgeschnitten": _fest(lambda r, a: _poly([(0, 0), (0.78, 0), (1, 0.22), (1, 1), (0.22, 1), (0, 0.78)], r)),
                  "Gefaltete Ecke": _fest(lambda r, a: _poly([(0, 0), (1, 0), (1, 0.75), (0.75, 1), (0, 1)], r))}),
    ("Standardformen", {"Ellipse": _fest(_ellipse_form), "Dreieck": _dreieck(0.5),
                        "Rechtwinkliges Dreieck": _fest(lambda r, a: _poly([(0, 0), (1, 1), (0, 1)], r)),
                        "Parallelogramm": _parallelogramm(0.25), "Trapez": _trapez(0.22),
                        "Raute": _fest(lambda r, a: _poly([(0.5, 0), (1, 0.5), (0.5, 1), (0, 0.5)], r)), "Fünfeck": _fest(_vieleck(5)),
                        "Sechseck": _fest(_vieleck(6, 0)), "Siebeneck": _fest(_vieleck(7)), "Achteck": _fest(_vieleck(8, 22.5)),
                        "Zehneck": _fest(_vieleck(10)), "Zwölfeck": _fest(_vieleck(12)), "Kreuz": _kreuz(0.34),
                        "Zylinder": _fest(_zylinder), "Ring": _ring(0.25), "Herz": _fest(_herz), "Tropfen": _fest(_tropfen), "Mond": _fest(_mond),
                        "Smiley": _fest(_smiley), "Wolke": _fest(_wolke),
                        "Blitz": _fest(lambda r, a: _poly([(0.4, 0), (0.75, 0.38), (0.58, 0.45), (0.95, 1), (0.35, 0.58), (0.52, 0.5), (0.1, 0.12)], r))}),
    ("Blockpfeile", {"Pfeil nach rechts": _pfeil("rechts", 0.5, 0.4), "Pfeil nach links": _pfeil("links", 0.5, 0.4),
                     "Pfeil nach oben": _pfeil("oben", 0.5, 0.4), "Pfeil nach unten": _pfeil("unten", 0.5, 0.4),
                     "Pfeil links und rechts": _doppelpfeil(True, 0.5, 0.25), "Pfeil oben und unten": _doppelpfeil(False, 0.5, 0.25),
                     "Pfeil in vier Richtungen": _fest(lambda r, a: _poly([(0.5, 0), (0.65, 0.15), (0.58, 0.15), (0.58, 0.42), (0.85, 0.42), (0.85, 0.35),
                                                                            (1, 0.5), (0.85, 0.65), (0.85, 0.58), (0.58, 0.58), (0.58, 0.85), (0.65, 0.85),
                                                                            (0.5, 1), (0.35, 0.85), (0.42, 0.85), (0.42, 0.58), (0.15, 0.58), (0.15, 0.65),
                                                                            (0, 0.5), (0.15, 0.35), (0.15, 0.42), (0.42, 0.42), (0.42, 0.15), (0.35, 0.15)], r)),
                     "Fünfeck-Pfeil": _fuenfeckpfeil(0.3),
                     "Winkelpfeil": _fest(lambda r, a: _poly([(0, 0), (0.7, 0), (1, 0.5), (0.7, 1), (0, 1), (0.3, 0.5)], r)),
                     "Eingekerbter Pfeil": _fest(lambda r, a: _poly([(0, 0.25), (0.6, 0.25), (0.6, 0), (1, 0.5), (0.6, 1), (0.6, 0.75), (0, 0.75), (0.15, 0.5)], r))}),
    ("Formelformen", {"Plus": _fest(lambda r, a: _poly([(0.38, 0.1), (0.62, 0.1), (0.62, 0.38), (0.9, 0.38), (0.9, 0.62), (0.62, 0.62), (0.62, 0.9),
                                                        (0.38, 0.9), (0.38, 0.62), (0.1, 0.62), (0.1, 0.38), (0.38, 0.38)], r)),
                      "Minus": _fest(lambda r, a: _poly([(0.1, 0.38), (0.9, 0.38), (0.9, 0.62), (0.1, 0.62)], r)),
                      "Mal": _fest(lambda r, a: _poly([(0.2, 0.1), (0.5, 0.4), (0.8, 0.1), (0.9, 0.2), (0.6, 0.5), (0.9, 0.8), (0.8, 0.9), (0.5, 0.6),
                                                       (0.2, 0.9), (0.1, 0.8), (0.4, 0.5), (0.1, 0.2)], r)),
                      "Gleich": _fest(_gleich), "Geteilt durch": _fest(_geteilt)}),
    ("Flussdiagramm", {"Prozess": _fest(_rechteck), "Alternativer Prozess": _rund(0.25),
                       "Verzweigung": _fest(lambda r, a: _poly([(0.5, 0), (1, 0.5), (0.5, 1), (0, 0.5)], r)),
                       "Daten": _fest(lambda r, a: _poly([(0.2, 0), (1, 0), (0.8, 1), (0, 1)], r)), "Dokument": _fest(_dokument), "Grenzstelle": _rund(0.5),
                       "Vorbereitung": _fest(lambda r, a: _poly([(0.2, 0), (0.8, 0), (1, 0.5), (0.8, 1), (0.2, 1), (0, 0.5)], r)),
                       "Manuelle Eingabe": _fest(lambda r, a: _poly([(0, 0.3), (1, 0), (1, 1), (0, 1)], r)),
                       "Manueller Vorgang": _fest(lambda r, a: _poly([(0, 0), (1, 0), (0.8, 1), (0.2, 1)], r)),
                       "Verbindungsstelle": _fest(_ellipse_form), "Gespeicherte Daten": _fest(_zylinder),
                       "Zusammenführen": _fest(lambda r, a: _poly([(0, 0), (1, 0), (0.5, 1)], r)),
                       "Auszug": _fest(lambda r, a: _poly([(0.5, 0), (1, 1), (0, 1)], r))}),
    ("Sterne und Banner", {"Stern mit 4 Zacken": _stern(4, 0.38), "Stern mit 5 Zacken": _stern(5, 0.42), "Stern mit 6 Zacken": _stern(6, 0.55),
                           "Stern mit 8 Zacken": _stern(8, 0.6), "Stern mit 10 Zacken": _stern(10, 0.68), "Stern mit 12 Zacken": _stern(12, 0.72),
                           "Stern mit 16 Zacken": _stern(16, 0.78), "Stern mit 24 Zacken": _stern(24, 0.82), "Stern mit 32 Zacken": _stern(32, 0.85),
                           "Explosion": _fest(lambda r, a: _poly([(0.05, 0.3), (0.32, 0.28), (0.35, 0.02), (0.52, 0.22), (0.78, 0.05), (0.72, 0.32), (0.98, 0.4),
                                                                  (0.75, 0.55), (0.9, 0.85), (0.6, 0.72), (0.45, 0.98), (0.36, 0.72), (0.08, 0.8), (0.22, 0.55)], r)),
                           "Welle": _fest(_welle), "Fahne": _fest(_fahne)}),
    ("Legenden", {"Rechteckige Legende": _fest(_legende(_rechteck)), "Abgerundete Legende": _fest(_legende(lambda r, a: _rundrechteck(r, min(r.width, r.height) * 0.18))),
                  "Ovale Legende": _fest(_legende(_ellipse_form)), "Wolkenlegende": _fest(_legende(_wolke))}),
)
_ALLE = {n: e for _k, formen in _KATEGORIEN for n, e in formen.items()} | {"Sprechblase": _fest(_sprechblase)}   # Sprechblase: Fenster „Form“, nicht in der Galerie
_NAMEN = {n.casefold(): n for n in _ALLE}
_VEREINIGT = frozenset({"Wolke", "Tropfen", "Rechteckige Legende", "Abgerundete Legende", "Ovale Legende", "Wolkenlegende", "Sprechblase"})
_EIGENE = frozenset({"rechteck", "abgerundet", "abgerundetes_rechteck", "ellipse", "kreis", "linie", "pfeil", "freiform"} | {f.casefold() for f in _GRUNDFORMEN})

KATALOG_KATEGORIEN: tuple[tuple[str, tuple[str, ...]], ...] = tuple((k, tuple(formen)) for k, formen in _KATEGORIEN)


def _name(name: str) -> str | None:
    """Der Katalogname zu ``name`` (Groß- und Kleinschreibung egal); ``None``, wenn es die Form nicht gibt."""
    return _NAMEN.get(str(name).casefold())


def katalog_hat(name: str) -> bool:
    """Wahr, wenn es die Form im Katalog gibt."""
    return _name(name) is not None


def katalog_linie(name: str) -> bool:
    """Wahr, wenn die Form eine Linie ist (nur Strich, keine Füllung)."""
    return _name(name) in _LINIEN


def katalog_vereinigt(name: str) -> bool:
    """Wahr, wenn die Form als Vereinigung ihrer Teilpfade gezeichnet wird (eine Außenlinie ohne innere Kanten)."""
    return _name(name) in _VEREINIGT


def katalog_zeichnet(name: str, adj=None) -> bool:
    """Wahr, wenn der Umriss aus dem Katalog kommt: jede Katalogform, die der Kern nicht als eigene Grundform kennt, und eine Grundform mit Werten
    ihrer Anpassungsgriffe."""
    n = _name(name)
    return n is not None and (str(name).casefold() not in _EIGENE or bool(adj and _ALLE[n][1]))


def katalog_anpassung(name: str) -> tuple[tuple[float, ...], tuple[tuple[float, float], ...]]:
    """(Standardwerte, Grenzen) der Anpassungsgriffe; leer, wenn die Form keine hat."""
    n = _name(name)
    return (tuple(_ALLE[n][1]), tuple(_ALLE[n][2])) if n is not None else ((), ())


def katalog_werte(name: str, adj=None) -> list[float]:
    """Die Parameter mit Standardwerten für fehlende Stellen, auf die Grenzen begrenzt."""
    standard, grenzen = katalog_anpassung(name)
    adj = list(adj or [])
    return [min(max(float(adj[i]) if i < len(adj) else standard[i], lo), hi) for i, (lo, hi) in enumerate(grenzen)]


def katalog_pfad(name: str, r: Rect, adj=None) -> tuple | None:
    """Der Umriss der Form in ``r`` (Bildpunkte); ``None``, wenn es die Form nicht gibt."""
    n = _name(name)
    return None if n is None else tuple(_ALLE[n][0](r, katalog_werte(n, adj)))


def katalog_norm(name: str, adj=None) -> list | None:
    """Der Umriss als Anweisungen von 0 bis 1 der Formgröße (freie Geometrie beim Speichern); ``None``, wenn es die Form nicht gibt."""
    ops = katalog_pfad(name, Rect(0, 0, _BEZUG, _BEZUG), adj)
    return None if ops is None else [[o[0]] + [round(v / _BEZUG, 5) for v in o[1:]] for o in ops]
