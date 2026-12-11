"""Zeichnet die SmartArt-Layouts über das Zeichenziel des Kerns (``RenderTarget``): Formen, Pfeile, Text und die Bilder der Knoten.

Jedes Layout rechnet in natürlichen Bildpunkten (Breite ``BREITE``, Höhe je Layout). ``zeichne_smartart`` bildet dieses natürliche Bild auf das
Zielrechteck ab (gestreckt, bei Schreibrichtung von rechts gespiegelt; Text und Bilder bleiben ungespiegelt). Dabei entstehen die Rechtecke der
Knoten, der Bildfelder und der Felder mit Aufzählungspunkten, die ``smartart_knoten`` ohne zu zeichnen liefert."""
from __future__ import annotations

import base64
import dataclasses
import math

from core.geometrie import Point, Rect
from core.textsatz import FontSpec
from core.formatierung.farben import Farbe
from core.formatierung.schrift import standard_engine
from core.diagramme.formatierung import effekt_von, linie_keine
from core.layout.drucklayout.ausgabe import (FX_SCHLUESSEL, PX, LinearGradient, RenderTarget, Style, dunkler, fuell_dict, fuell_style, heller, linie_stile,
                                             raster_dekodieren, rgba, teil_zeichnen)
from .smartart_daten import BULLET, FARBEN, MEHRFARBIG, knoten_von, knotentext
from .smartart_zeichnen_daten import baum, beginnen, format_von, grundschrift_setzen, gruppen, schrift, schrift_uebernehmen

# ---- Geometrie und Farben des SmartArt (Kern, keine Oberflächenwerte) ------------------------------------------------------------------
BREITE = 520                         # natürliche Breite jedes Layouts in Bildpunkten
STIFT_FEIN = 1.0                     # Rahmen des Bildfelds
STIFT_AUSWAHL = 1.5                  # Umriss der Formen, Verbindungslinien
STIFT_BETONT = 2.0                   # Rand im Stil „Hell“, Pfeile
STIFT_STARK = 3.0                    # Rand im Stil „Kräftig“, Achse der Zeitachse, Mitte des Segmentzyklus
RAND_SPALTE_OBEN = 36                # Abstand der Spaltenkarte vom oberen Bildrand (Spaltenliste)
RAND_SPALTE_ABZUG = 44               # Höhe, die oben und unten von der Spaltenkarte abgezogen wird
ABSTAND_STAPEL = 10                  # Versatz je Karte im Kartenprozess
HOEHE_STAPEL = 70                    # Höhe einer Karte im Kartenprozess
RADIUS_KACHEL = 6                    # Ecken der Spaltenkarte
RADIUS_KARTE = 4                     # Ecken der Karten im Kartenprozess
GLANZ = (255, 255, 255, 55)          # Glanz auf den Formen im Stil „3D“
DECKKRAFT_KREIS = 215                # Deckkraft der kleinen Kreise der Kreisbeziehung
HELL_GRENZE = 150                    # ab dieser Helligkeit (HSL) des Grunds wird die Schrift dunkel
WEISS = rgba(Farbe.WEISS)
TINTE = rgba(Farbe.TINTE_DUNKEL)
GRAU = rgba(Farbe.GRAU)
_KREIS = 0.5522847498                # Viertelkreis als Bézierkurve
_BILDER: dict[str, tuple[bytes, tuple[int, int] | None]] = {}


# ---- Farben ------------------------------------------------------------------------------------------------------------------------
def _stilfarbe(stil: int, c: tuple) -> tuple:
    """Die Füllfarbe, die der Formenstil aus der Farbe macht (für den Textkontrast)."""
    return heller(c, 185) if stil == 2 else dunkler(c, 112) if stil == 3 else c


def _helligkeit(c: tuple) -> float:
    """Helligkeit (HSL, 0…255) der Farbe."""
    return (max(c[:3]) + min(c[:3])) / 2


def _text_farbe(c: tuple) -> tuple:
    """Weiße oder dunkle Schrift je nach Hintergrund."""
    return WEISS if _helligkeit(c) < HELL_GRENZE else TINTE


def _farbe_aus(text, standard: tuple) -> tuple:
    """Farbtext als RGBA; bei fehlender oder unlesbarer Angabe ``standard``."""
    try:
        return rgba(text) if text else standard
    except (ValueError, IndexError, TypeError, AttributeError):
        return standard


def _hex(c: tuple) -> str:
    """Farbe als ``#rrggbb`` (ohne Deckkraft)."""
    return "#%02x%02x%02x" % tuple(c[:3])


def _textfarbe(t: dict, standard: tuple) -> tuple:
    """Farbe des Textes aus dem Textformat mit Transparenz; „Keine Füllung“, Muster und Bild sind ganz durchsichtig."""
    e = effekt_von(t)
    if e.get("fuell") in ("keine", "muster", "bild"):
        return 0, 0, 0, 0
    c = _farbe_aus(e.get("farbe") or t.get("farbe"), standard)
    if e.get("fuell") == "verlauf" and e.get("verlauf"):
        c = _farbe_aus(e["verlauf"].get("farbe1"), c)
    deck = max(0.0, min(1.0, 1.0 - float(e.get("transparenz", 0) or 0) / 100.0))
    return c[0], c[1], c[2], round(255 * deck)


def _effekte(fm: dict) -> dict:
    """Die Effekte eines Knotenformats für ``teil_zeichnen`` (``True`` = Vorgabe; ältere Angabe ``radius`` des Leuchtens als Größe)."""
    fx = {}
    for k in FX_SCHLUESSEL:
        v = fm.get(k)
        if not v:
            continue
        v = {} if v is True else dict(v)
        if k == "leuchten" and "radius" in v and "groesse" not in v:
            v["groesse"] = v.pop("radius")
        fx[k] = v or True
    return fx


# ---- Pfade -------------------------------------------------------------------------------------------------------------------------
def _rund_ops(r: Rect, rund: float) -> list:
    """Rechteck mit gerundeten Ecken (Radius höchstens die halbe Seite, wie bei Qt) als Pfad."""
    rx, ry = min(max(0.0, rund), r.width / 2), min(max(0.0, rund), r.height / 2)
    if rx <= 0 or ry <= 0:
        return [("R", r.x, r.y, r.width, r.height)]
    x0, y0, x1, y1 = r.x, r.y, r.right, r.bottom
    kx, ky = rx * _KREIS, ry * _KREIS
    return [("M", x0 + rx, y0), ("L", x1 - rx, y0), ("C", x1 - rx + kx, y0, x1, y0 + ry - ky, x1, y0 + ry), ("L", x1, y1 - ry),
            ("C", x1, y1 - ry + ky, x1 - rx + kx, y1, x1 - rx, y1), ("L", x0 + rx, y1), ("C", x0 + rx - kx, y1, x0, y1 - ry + ky, x0, y1 - ry),
            ("L", x0, y0 + ry), ("C", x0, y0 + ry - ky, x0 + rx - kx, y0, x0 + rx, y0), ("Z",)]


def _bogen(mx: float, my: float, r: float, start: float, spanne: float) -> list[tuple[float, float]]:
    """Punkte eines Kreisbogens; Winkel in Grad gegen den Uhrzeigersinn ab drei Uhr (wie bei Qt)."""
    n = max(2, int(abs(spanne) / 3) + 1)
    return [(mx + r * math.cos(math.radians(start + spanne * k / n)), my - r * math.sin(math.radians(start + spanne * k / n))) for k in range(n + 1)]


def _alle(n: dict):
    """Knoten und alle Nachkommen."""
    yield n
    for k in n["k"]:
        yield from _alle(k)


def _knotenbild(text: str) -> tuple[bytes, tuple[int, int] | None]:
    """(Bytes, (Breite, Höhe)) des Bildes eines Knotens aus seinem kodierten Text; Maße ``None``, wenn es nicht lesbar ist (zwischengespeichert)."""
    if text not in _BILDER:
        try:
            daten = base64.b64decode(text)
        except (ValueError, TypeError):
            daten = b""
        masse = None
        if daten[:8] == b"\x89PNG\r\n\x1a\n" and len(daten) >= 24:
            masse = (int.from_bytes(daten[16:20], "big"), int.from_bytes(daten[20:24], "big"))
        elif daten:
            roh = raster_dekodieren(daten)
            masse = (roh[0], roh[1]) if roh else None
        if len(_BILDER) > 16:
            _BILDER.clear()
        _BILDER[text] = (daten, masse if masse and masse[0] > 0 and masse[1] > 0 else None)
    return _BILDER[text]


# ---- Zeichenlauf -------------------------------------------------------------------------------------------------------------------
class _Lauf:
    """Ein Zeichenlauf: Daten, natürliche Größe, Abbildung auf das Ziel und die Register der Knoten-, Bild- und Punktfelder. Ohne Ziel wird
    nur gemessen."""

    def __init__(self, daten: dict, ziel: RenderTarget | None = None, rect: Rect | None = None, engine=None):
        kn = knoten_von(daten)
        beginnen(kn, [k.get("format") for k in kn], daten.get("format") or {})
        self.daten = daten
        self.pts = [(k["ebene"], knotentext(k)) for k in kn] or [(0, "…")]
        self.ids = [k["id"] for k in kn]
        self.bilder = [k.get("bild") for k in kn]
        self.stil = int(daten.get("stil", 1))
        self.rtl = bool(daten.get("rtl"))
        self.hier = daten.get("hierarchie", "standard")
        self.mehrfarbig = daten.get("farben") in MEHRFARBIG
        self.b, self.h = float(BREITE), 0.0
        self.knoten: dict = {}
        self.bildfelder: dict = {}
        self.punktfelder: dict = {}
        self.ziel, self.rect, self.engine = ziel, rect, engine
        self.sx = self.sy = self.s = self.st = 1.0

    def flaeche(self, h: float) -> None:
        """Die natürliche Höhe des Layouts festlegen (vor dem ersten Zeichnen) und daraus die Abbildung auf das Ziel."""
        self.h = float(h)
        if self.rect is not None:
            self.sx = self.rect.width / int(self.b)
            self.sy = self.rect.height / max(1, int(self.h))
            self.s = math.sqrt(abs(self.sx * self.sy))
            self.st = min(self.sx, self.sy)

    # ---- Farben des Schemas
    def farbe(self, ebene: int) -> tuple:
        """Farbe der Ebene aus dem Farbschema (mehrfarbig: je Eintrag wechselnd)."""
        f = FARBEN.get(self.daten.get("farben", "Blau"), FARBEN["Blau"])
        return rgba(f[min(ebene, 2)] if not self.mehrfarbig else f[ebene % 3])

    def bunt(self, i: int) -> tuple:
        """Farbe je Eintrag beim mehrfarbigen Schema, sonst die der obersten Ebene."""
        return self.farbe(i if self.mehrfarbig else 0)

    # ---- Abbildung auf das Ziel
    def _punkt(self, x: float, y: float) -> tuple[float, float]:
        """Natürlicher Punkt im Ziel (gespiegelt bei Schreibrichtung von rechts)."""
        return self.rect.x + ((self.b - x) if self.rtl else x) * self.sx, self.rect.y + y * self.sy

    def _im_ziel(self, r: Rect) -> Rect:
        """Natürliches Rechteck im Ziel (seine Lage gespiegelt, es selbst nicht)."""
        x = self.b - r.right if self.rtl else r.x
        return Rect(self.rect.x + x * self.sx, self.rect.y + r.y * self.sy, r.width * self.sx, r.height * self.sy)

    def _ops(self, ops: list) -> list:
        """Pfadanweisungen in natürlichen Bildpunkten als Anweisungen im Ziel."""
        out = []
        for o in ops:
            if o[0] == "Z":
                out.append(o)
            elif o[0] == "E":
                out.append(("E", *self._punkt(o[1], o[2]), o[3] * self.sx, o[4] * self.sy))
            elif o[0] == "R":
                t = self._im_ziel(Rect(*o[1:]))
                out.append(("R", t.x, t.y, t.width, t.height))
            else:
                w = [o[0]]
                for i in range(1, len(o), 2):
                    w += self._punkt(o[i], o[i + 1])
                out.append(tuple(w))
        return out

    # ---- Stile
    def pinsel(self, farbe: tuple) -> Style:
        """Fläche in der Farbe."""
        return Style(color=farbe, width=0, filled=True)

    def stift(self, farbe: tuple, breite: float) -> Style:
        """Linie in der Farbe und Breite (natürliche Bildpunkte)."""
        return Style(color=farbe, width=breite * self.s, join="bevel")

    def fuellen(self, c: tuple, r: Rect) -> tuple[Style | None, Style | None]:
        """(Füllung, Linie) nach dem Formenstil: 0 flach (ohne Rand), 1 einfach, 2 hell (Farbrand), 3 kräftig (dicker dunkler Rand), 4 3D (Verlauf)."""
        s, f = self.stil, _stilfarbe(self.stil, c)
        if s == 0:
            return self.pinsel(f), None
        if s == 2:
            return self.pinsel(f), self.stift(c, STIFT_BETONT)
        if s == 3:
            return self.pinsel(f), self.stift(dunkler(c, 170), STIFT_STARK)
        if s == 4:
            t = self._im_ziel(r) if self.rect is not None else r
            oben, unten = heller(c, 150), dunkler(c, 120)
            verlauf = LinearGradient(Point(t.x, t.y), Point(t.x, t.bottom), ((0.0, oben), (1.0, unten)))
            return Style(color=oben, width=0, filled=True, fill=verlauf), self.stift(dunkler(c, 150), STIFT_AUSWAHL)
        return self.pinsel(f), self.stift(dunkler(c, 125), STIFT_AUSWAHL)

    def _format(self, r: Rect, c: tuple, fm: dict, fuell: Style | None, linie: Style | None) -> tuple[Style | None, Style | None]:
        """Füllung, Effekte und Linie des eigenen Formats über dem Formenstil. Mit Effekten liegt die Füllung samt Effekten als Fläche unter der Form."""
        fu, li, fx = fm.get("fuell"), fm.get("linie"), _effekte(fm)
        if fx:
            if self.ziel is not None:
                teil_zeichnen(self.ziel, self.engine or standard_engine(), self._im_ziel(r), {"fuell": fu if fuell_dict(fu) else _hex(c), **fx}, c)
            fuell = None
        elif fu is not None:
            fuell = fuell_style(fu, self._im_ziel(r)) if self.rect is not None else None
        if li:
            stile = [] if linie_keine(li) else linie_stile(li, (*dunkler(c, 125)[:3], 255), PX)
            linie = dataclasses.replace(stile[0], width=stile[0].width * self.s) if stile else None
        return fuell, linie

    # ---- Zeichnen
    def pfad(self, ops: list, fuell: Style | None, linie: Style | None) -> None:
        """Pfad (natürliche Bildpunkte) füllen und umranden."""
        if self.ziel is None:
            return
        t = self._ops(ops)
        if fuell is not None:
            self.ziel.draw_path(t, fuell)
        if linie is not None and linie.width > 0:
            self.ziel.draw_path(t, linie)

    def rechteck(self, r: Rect, fuell: Style | None, linie: Style | None) -> None:
        """Rechteck zeichnen."""
        self.pfad([("R", r.x, r.y, r.width, r.height)], fuell, linie)

    def ellipse(self, mx: float, my: float, rx: float, ry: float, fuell: Style | None, linie: Style | None) -> None:
        """Ellipse um den Mittelpunkt zeichnen."""
        self.pfad([("E", mx, my, rx, ry)], fuell, linie)

    def vieleck(self, punkte: list, fuell: Style | None, linie: Style | None) -> None:
        """Geschlossenes Vieleck zeichnen."""
        self.pfad([("M", *punkte[0])] + [("L", *q) for q in punkte[1:]] + [("Z",)], fuell, linie)

    def linien(self, strecken: list, farbe: tuple, breite: float) -> None:
        """Einzelne Strecken ((x, y), (x, y)) zeichnen."""
        ops = []
        for a, e in strecken:
            ops += [("M", *a), ("L", *e)]
        self.pfad(ops, None, self.stift(farbe, breite))

    def pfeil(self, a: tuple, e: tuple, farbe: tuple) -> None:
        """Pfeil von a nach e."""
        w = math.atan2(e[1] - a[1], e[0] - a[0])
        self.linien([(a, e)] + [(e, (e[0] - 9 * math.cos(w - d), e[1] - 9 * math.sin(w - d))) for d in (0.45, -0.45)], farbe, STIFT_BETONT)

    def schrift_fuer(self, text: str, groesse: float) -> None:
        """Grundschrift passend zum Text (mit Aufzählungspunkten höchstens 9 pt)."""
        grundschrift_setzen(groesse if "\n" not in text else min(groesse, 9.0))

    def text_box(self, r: Rect, text: str, farbe: tuple, ausr: str = "center", umbruch: bool = True) -> None:
        """Text in der aktuellen Schrift senkrecht mittig in ``r`` setzen (nie gespiegelt)."""
        if self.ziel is None or not text:
            return
        f = schrift()
        spec = FontSpec(f.family, f.size_pt * self.st, f.weight, f.italic)
        self.ziel.draw_text_box(text, self._im_ziel(r), spec, Style(color=farbe), ausr, umbruch, "center")

    def text(self, r: Rect, t: str, grund: tuple, groesse: float = 11.0) -> None:
        """Text mittig im Rechteck; die Schriftfarbe richtet sich nach dem Grund."""
        self.schrift_fuer(t, groesse)
        self.text_box(r, t, _text_farbe(_stilfarbe(self.stil, grund)))

    def zeilen(self, r: Rect, zeilen: list[str], grund: tuple, kopf: str = "") -> None:
        """Aufzählungszeilen linksbündig in ``r`` (Schriftfarbe nach dem Grund); ``kopf`` steht vorweg, wenn gegeben."""
        self.schrift_fuer("x", 10.0)
        t = "\n".join(([kopf] if kopf else []) + [BULLET + z for z in zeilen])
        self.text_box(r, t, _text_farbe(_stilfarbe(self.stil, grund)), "left", False)

    def kasten(self, r: Rect, text: str, c: tuple, rund: float = 8, nr=None) -> None:
        """Kasten mit Text; das eigene Format des Knotens (Füllung, Linie, Effekte, Text) liegt über dem Formenstil."""
        fm = format_von(nr)
        fuell, linie = self.fuellen(c, r)
        if fm:
            fuell, linie = self._format(r, c, fm, fuell, linie)
        self.pfad(_rund_ops(r, rund), fuell, linie)
        if self.stil == 4:                                                   # Glanz: die obere Hälfte heller
            self.pfad(_rund_ops(Rect(r.x + 2, r.y + 2, r.width - 4, r.height / 2 - 2), rund), self.pinsel(GLANZ), None)
        farbe = _text_farbe(_stilfarbe(self.stil, c))
        self.schrift_fuer(text, 11.0)
        t = (fm or {}).get("text")
        if t:
            schrift_uebernehmen(t)
            if t.get("farbe") or t.get("effekt"):
                farbe = _textfarbe(t, farbe)
        self.text_box(r.adjusted(6, 3, -6, -3), text, farbe)
        self.merke(nr, r)
        if "\n" in text:                                                     # Kasten mit Aufzählungspunkten: Überschrift und Punkte gemeinsam schreibbar
            self.merke_punktfeld(nr, r, True)

    def knotenbild(self, i, r: Rect) -> bool:
        """Das Bild des Knotens Nummer ``i`` füllt sein Bildfeld ``r`` (mittig beschnitten, nie gespiegelt); ``False``, wenn der Knoten keines hat."""
        text = self.bilder[i] if i is not None and 0 <= i < len(self.bilder) else None
        if not text or self.ziel is None:
            return False
        daten, masse = _knotenbild(text)
        if masse is None:
            return False
        w, h = masse
        seite = min(w, h * r.width / max(1.0, r.height))                    # Ausschnitt im Seitenverhältnis des Feldes
        hoch = seite * r.height / max(1.0, r.width)
        quelle = Rect((w - seite) / 2 / w, (h - hoch) / 2 / h, seite / w, hoch / h)
        self.ziel.draw_image(daten, self._im_ziel(r), smooth=True, source_rect=quelle)
        return True

    # ---- Register
    def _gespiegelt(self, r: Rect) -> tuple[float, float, float, float]:
        """Rechteck (x, y, b, h) in natürlichen Bildpunkten, bei Schreibrichtung von rechts gespiegelt."""
        return (self.b - r.right if self.rtl else r.x), r.y, r.width, r.height

    def merke(self, i, r: Rect) -> None:
        """Rechteck des Knotens Nummer ``i`` (Stelle in der Knotenliste) merken."""
        if i is not None and 0 <= i < len(self.ids):
            self.knoten[self.ids[i]] = self._gespiegelt(r)

    def merke_mehrere(self, nummern, r: Rect) -> None:
        """Dasselbe Rechteck für mehrere Knoten merken."""
        for nj in nummern:
            self.merke(nj, r)

    def merke_punktfeld(self, i, r: Rect, mit_kopf: bool) -> None:
        """Feld mit den Aufzählungspunkten des Knotens Nummer ``i`` merken; ``mit_kopf``: die Überschrift steht mit im Feld."""
        if i is not None and 0 <= i < len(self.ids):
            self.punktfelder[self.ids[i]] = (self._gespiegelt(r), bool(mit_kopf))

    def merke_bildfeld(self, i, r: Rect) -> None:
        """Bildfeld des Knotens Nummer ``i`` merken."""
        if i is not None and 0 <= i < len(self.ids):
            self.bildfelder[self.ids[i]] = self._gespiegelt(r)


# ---- Layouts -----------------------------------------------------------------------------------------------------------------------
def _spalten(z: _Lauf) -> None:
    """Layout Spalten zeichnen."""
    g = gruppen(z.pts)
    n = len(g)
    bw = (z.b - 16 - (n - 1) * 10) / n
    zeilen = max(len(k) for _i, _t, k in g)
    h = 16 + 50 + max(1, zeilen) * 34 + 14
    z.flaeche(h)
    for i, (ni, t, kinder) in enumerate(g):
        x = 8 + i * (bw + 10)
        c = z.bunt(i)
        z.pfad(_rund_ops(Rect(x, RAND_SPALTE_OBEN, bw, int(h) - RAND_SPALTE_ABZUG), RADIUS_KACHEL), z.pinsel(heller(c, 185)), z.stift(dunkler(c, 125), STIFT_AUSWAHL))
        z.kasten(Rect(x, 8, bw, 44), t, c, nr=ni)
        for j, (nj, k) in enumerate(kinder):
            r = Rect(x + 4, 60 + j * 34, bw - 8, 30)
            z.text(r, k, heller(c, 185))
            z.merke(nj, r)


def _gruppenliste(z: _Lauf) -> None:
    """Layout Gruppenliste zeichnen."""
    g = gruppen(z.pts)
    z.flaeche(16 + len(g) * 62)
    for i, (ni, t, kinder) in enumerate(g):
        y = 8 + i * 62
        z.kasten(Rect(8, y, 130, 54), t, z.bunt(i), nr=ni)
        n = max(1, len(kinder))
        kw = (z.b - 16 - 146 - (n - 1) * 8) / n
        for j, (nj, k) in enumerate(kinder):
            z.kasten(Rect(146 + j * (kw + 8), y + 6, kw, 42), k, z.farbe(1 if not z.mehrfarbig else i), 6, nr=nj)


def _matrix(z: _Lauf) -> None:
    """Layout Matrix zeichnen."""
    n = len(z.pts)
    sp = 2 if n > 1 else 1
    zl = -(-n // sp)
    kw, kh = (z.b - 16 - (sp - 1) * 10) / sp, 84
    z.flaeche(16 + zl * kh + (zl - 1) * 10)
    for i, (_e, t) in enumerate(z.pts):
        zeile, s = divmod(i, sp)
        c = z.bunt(i) if z.mehrfarbig else z.farbe(0 if (zeile + s) % 2 == 0 else 1)
        z.kasten(Rect(8 + s * (kw + 10), 8 + zeile * (kh + 10), kw, kh), t, c, 10, nr=i)


def _chevron(z: _Lauf) -> None:
    """Layout Chevron zeichnen."""
    je = 4
    zeilen = -(-len(z.pts) // je)
    n = min(len(z.pts), je)
    sp = 14.0
    w = (z.b - 16 + (n - 1) * 8) / n                                           # Pfeile greifen ineinander
    z.flaeche(16 + zeilen * 84)
    for i, (_e, t) in enumerate(z.pts):
        zeile, s = divmod(i, je)
        x, y, h = 8 + s * (w - 8), 8 + zeile * 84, 72
        c = z.bunt(i)
        poly = [(x, y), (x + w - sp, y), (x + w, y + h / 2), (x + w - sp, y + h), (x, y + h), (x + sp, y + h / 2)]
        z.vieleck(poly, *z.fuellen(c, Rect(x, y, w, h)))
        z.text(Rect(x + sp + 4, y + 4, w - 2 * sp - 8, h - 8), t, c, 10.5)
        z.merke(i, Rect(x, y, w, h))


def _radial(z: _Lauf) -> None:
    """Radiales Layout zeichnen."""
    h = 380
    z.flaeche(h)
    mx, my = z.b / 2, h / 2
    rest = z.pts[1:]
    n = max(1, len(rest))
    pos = [(mx + 190 * math.cos(-math.pi / 2 + 2 * math.pi * i / n), my + 135 * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(len(rest))]

    def rand(dx: float, dy: float, hb: float, hh: float) -> float:
        """Anteil des Wegs vom Mittelpunkt bis zum Rand eines Kastens mit den halben Seiten ``hb`` und ``hh``."""
        return min(hb / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    for q in pos:                                                              # Pfeile vom Kern zu den Kästen, jeweils am Rand der Kästen
        dx, dy = q[0] - mx, q[1] - my
        t0, t1 = rand(dx, dy, 62 + 4, 40 + 4), 1 - rand(dx, dy, 56 + 4, 24 + 4)
        if t1 > t0:
            z.pfeil((mx + dx * t0, my + dy * t0), (mx + dx * t1, my + dy * t1), GRAU)
    for i, q in enumerate(pos):
        z.kasten(Rect(q[0] - 56, q[1] - 24, 112, 48), rest[i][1], z.farbe(1 if not z.mehrfarbig else i + 1), 24, nr=i + 1)
    z.kasten(Rect(mx - 62, my - 40, 124, 80), z.pts[0][1], z.farbe(0), 40, nr=0)


def _zielscheibe(z: _Lauf) -> None:
    """Layout Zielscheibe zeichnen."""
    n = len(z.pts)
    band = 34.0
    rad = max(150.0, band * n + 20)
    z.flaeche(2 * rad + 16)
    mx, my = z.b / 2, rad + 8
    for i, (_e, t) in enumerate(z.pts):
        r = rad - i * (rad - 20) / n
        c = z.bunt(i) if z.mehrfarbig else heller(z.farbe(min(i, 2)), 100 + 25 * max(0, i - 2))
        z.ellipse(mx, my, r, r, *z.fuellen(c, Rect(mx - r, my - r, 2 * r, 2 * r)))
        feld = Rect(mx - r * 0.7, my - r + 4, r * 1.4, (rad - 20) / n - 6 if n > 1 else 40)
        z.text(feld, t, c)
        z.merke(i, feld)


def _trichter(z: _Lauf) -> None:
    """Layout Trichter zeichnen."""
    n = len(z.pts)
    zh = 54
    z.flaeche(16 + n * zh)
    mitte, halb = z.b / 2, (z.b - 16) / 2
    for i, (_e, t) in enumerate(z.pts):
        oben, unten = 8 + i * zh, 8 + (i + 1) * zh - 4
        bo, bu = halb * (1 - i / (n + 1)), halb * (1 - (i + 1) / (n + 1))
        c = z.farbe(i if z.mehrfarbig else min(i, 2))
        z.vieleck([(mitte - bo, oben), (mitte + bo, oben), (mitte + bu, unten), (mitte - bu, unten)], *z.fuellen(c, Rect(mitte - bo, oben, 2 * bo, unten - oben)))
        z.text(Rect(mitte - bu * 0.85, oben, bu * 1.7, unten - oben), t, c)
        z.merke(i, Rect(mitte - bo, oben, 2 * bo, unten - oben))


def _zeitachse(z: _Lauf) -> None:
    """Layout Zeitachse zeichnen."""
    n = len(z.pts)
    z.flaeche(220)
    y = 110.0
    z.linien([((8, y), (z.b - 8, y))], GRAU, STIFT_STARK)
    raster = (z.b - 16) / n
    for i, (_e, t) in enumerate(z.pts):
        x = 8 + raster * (i + 0.5)
        c = z.bunt(i)
        oben = i % 2 == 0
        z.linien([((x, y), (x, y - 26 if oben else y + 26))], GRAU, STIFT_AUSWAHL)
        bw = min(raster - 6, 120)
        z.kasten(Rect(x - bw / 2, y - 80 if oben else y + 26, bw, 54), t, c, nr=i)
        z.ellipse(x, y, 8, 8, *z.fuellen(c, Rect(x - 8, y - 8, 16, 16)))


def _stufen(z: _Lauf) -> None:
    """Layout Stufen zeichnen."""
    n = len(z.pts)
    sh = 44
    h = 16 + n * sh + 20
    z.flaeche(h)
    sw = (z.b - 16) / n
    for i, (_e, t) in enumerate(z.pts):
        r = Rect(8 + i * sw, h - 8 - (i + 1) * sh, sw - 4, (i + 1) * sh)
        z.kasten(r, "", z.bunt(i) if z.mehrfarbig else z.farbe(min(i, 2)), 4, nr=i)
        z.text(Rect(r.x + 2, r.y + 2, r.width - 4, 38), t, z.farbe(i if z.mehrfarbig else min(i, 2)), 10.5)


def _standard_baum(z: _Lauf, wurzeln: list) -> None:
    """Blätter nebeneinander, Eltern mittig über ihren Kindern; Assistenten stehen eine Zeile unter dem Eltern, die übrigen Kinder darunter."""
    blaetter = [0]
    maxz = [0]

    def zeilen(n: dict, zeile: int) -> None:
        """Baumebenen zählen."""
        n["z"] = zeile
        maxz[0] = max(maxz[0], zeile)
        ass = [c for c in n["k"] if c["a"]]
        for c in ass:
            zeilen(c, zeile + 1)
        for c in (c for c in n["k"] if not c["a"]):
            zeilen(c, zeile + 1 + (1 if ass else 0))

    def setze(n: dict) -> None:
        """Waagrechte Lage der Knoten festlegen."""
        if not n["k"]:
            n["x"] = blaetter[0]
            blaetter[0] += 1
        else:
            kinder = [c for c in n["k"] if c["a"]] + [c for c in n["k"] if not c["a"]]
            for k in kinder:
                setze(k)
            n["x"] = (kinder[0]["x"] + kinder[-1]["x"]) / 2
    for w in wurzeln:
        zeilen(w, 0)
        setze(w)
    spalten = max(1, blaetter[0])
    bw = min(130.0, (z.b - 16) / spalten - 8)
    z.flaeche(16 + (maxz[0] + 1) * 78)
    raster = (z.b - 16) / spalten

    def box(n: dict) -> Rect:
        """Rechteck eines Knotens."""
        return Rect(8 + n["x"] * raster + (raster - bw) / 2, 8 + n["z"] * 78, bw, 50)

    def mal(n: dict) -> None:
        """Knoten samt Verbindungen zeichnen."""
        r = box(n)
        for k in n["k"]:
            kr = box(k)
            mitte = (r.bottom + kr.y) / 2
            cx, kx = r.center.x, kr.center.x
            z.linien([((cx, r.bottom), (cx, mitte)), ((cx, mitte), (kx, mitte)), ((kx, mitte), (kx, kr.y))], GRAU, STIFT_AUSWAHL)
        z.kasten(r, n["t"], z.farbe(n["e"]), nr=n["i"])
        for k in n["k"]:
            mal(k)
    for w in wurzeln:
        mal(w)


def _haengend_baum(z: _Lauf, wurzeln: list, variante: str) -> None:
    """Hängende Layouts: die Kinder stehen untereinander neben einer senkrechten Linie unter dem Eltern (links, rechts oder abwechselnd beidseits)."""
    tiefe = max((n["e"] for w in wurzeln for n in _alle(w)), default=0)
    versatz = 26.0
    bw = max(70.0, min(150.0, z.b - 16 - (tiefe + 1) * versatz * (2 if variante == "beide" else 1)))
    zh = 46.0

    def platz(n: dict, x: float, zeile: int, seite: str) -> int:
        """Knoten bei Spalte x (linke Kante) und Zeile ``zeile``; → nächste freie Zeile. ``seite``: rechts | links | beide."""
        n["x"], n["z"], n["seite"] = x, zeile, seite
        if not n["k"]:
            return zeile + 1
        if seite == "beide":
            zz = {"rechts": zeile + 1, "links": zeile + 1}
            for j, c in enumerate(n["k"]):
                s = "rechts" if j % 2 == 0 else "links"
                cx = x + bw / 2 + 10 if s == "rechts" else x + bw / 2 - 10 - bw
                zz[s] = platz(c, cx, zz[s], s)
            return max(zz.values())
        zn = zeile + 1
        for c in n["k"]:
            zn = platz(c, x + versatz if seite == "rechts" else x - versatz, zn, seite)
        return zn
    zeile = 0
    for w in wurzeln:
        zeile = platz(w, 0.0, zeile, "beide" if variante == "beide" else variante.replace("haengend_", ""))
    alle = [n for w in wurzeln for n in _alle(w)]
    links = min(n["x"] for n in alle)
    breite = max(n["x"] for n in alle) + bw - links
    ox = 8 - links + max(0.0, (z.b - 16 - breite) / 2)
    z.flaeche(16 + zeile * zh + 4)

    def box(n: dict) -> Rect:
        """Rechteck eines Knotens."""
        return Rect(n["x"] + ox, 8 + n["z"] * zh, bw, zh - 8)

    def mal(n: dict) -> None:
        """Knoten samt Verbindungen zeichnen."""
        r = box(n)
        if n["k"]:
            tx = r.center.x if n["seite"] == "beide" else r.x + versatz / 2 if n["seite"] == "rechts" else r.right - versatz / 2
            strecken = [((tx, r.bottom), (tx, max(box(c).center.y for c in n["k"])))]
            for c in n["k"]:
                kr = box(c)
                strecken.append(((tx, kr.center.y), (kr.x if kr.center.x > tx else kr.right, kr.center.y)))
            z.linien(strecken, GRAU, STIFT_AUSWAHL)
        z.kasten(r, n["t"], z.farbe(n["e"]), 6, nr=n["i"])
        for c in n["k"]:
            mal(c)
    for w in wurzeln:
        mal(w)


def _organigramm(z: _Lauf) -> None:
    """Layout Organigramm zeichnen."""
    wurzeln = baum(z.pts)
    if z.hier in ("beide", "haengend_links", "haengend_rechts"):
        _haengend_baum(z, wurzeln, z.hier)
    else:
        _standard_baum(z, wurzeln)


def _liste(z: _Lauf) -> None:
    """Layout Liste zeichnen."""
    z.flaeche(16 + len(z.pts) * 46)
    for i, (e, t) in enumerate(z.pts):
        z.kasten(Rect(8 + e * 36, 8 + i * 46, z.b - 16 - e * 36, 38), t, z.farbe(e), nr=i)


def _prozess(z: _Lauf) -> None:
    """Layout Prozess zeichnen."""
    je_zeile = 4
    zeilen = -(-len(z.pts) // je_zeile)
    m = min(len(z.pts), je_zeile)
    bw = (z.b - 16 - (m - 1) * 34) / m
    z.flaeche(16 + zeilen * 96)
    for i, (_e, t) in enumerate(z.pts):
        zeile, s = divmod(i, je_zeile)
        r = Rect(8 + s * (bw + 34), 8 + zeile * 96, bw, 80)
        z.kasten(r, t, z.farbe(0 if not z.mehrfarbig else i), nr=i)
        if i < len(z.pts) - 1 and s < je_zeile - 1:
            z.pfeil((r.right + 4, r.center.y), (r.right + 30, r.center.y), GRAU)


def _zyklus(z: _Lauf) -> None:
    """Layout Zyklus zeichnen."""
    n = len(z.pts)
    durchm = 380
    z.flaeche(durchm + 16)
    mx, my, rad = z.b / 2, (durchm + 16) / 2, (durchm - 90) / 2
    pos = [(mx + rad * 1.35 * math.cos(-math.pi / 2 + 2 * math.pi * i / n), my + rad * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        a, c = pos[i], pos[(i + 1) % n]
        if n > 1:
            w = math.atan2(c[1] - a[1], c[0] - a[0])
            z.pfeil((a[0] + 62 * math.cos(w), a[1] + 30 * math.sin(w)), (c[0] - 66 * math.cos(w), c[1] - 33 * math.sin(w)), GRAU)
    for i, (_e, t) in enumerate(z.pts):
        z.kasten(Rect(pos[i][0] - 56, pos[i][1] - 26, 112, 52), t, z.farbe(i if z.mehrfarbig else 0), 26, nr=i)


def _pyramide(z: _Lauf) -> None:
    """Layout Pyramide zeichnen."""
    n = len(z.pts)
    zh = 54
    z.flaeche(16 + n * zh)
    mitte = z.b / 2
    for i, (_e, t) in enumerate(z.pts):
        oben, unten = 8 + i * zh, 8 + (i + 1) * zh - 4
        bo, bu = (i / n) * (z.b - 16) / 2, ((i + 1) / n) * (z.b - 16) / 2
        c = z.farbe(i if z.mehrfarbig else min(i, 2))
        z.vieleck([(mitte - bo, oben), (mitte + bo, oben), (mitte + bu, unten), (mitte - bu, unten)], *z.fuellen(c, Rect(mitte - bu, oben, 2 * bu, unten - oben)))
        z.text(Rect(mitte - bu * 0.8, oben, bu * 1.6, unten - oben), t, c)
        z.merke(i, Rect(mitte - bu, oben, 2 * bu, unten - oben))


# ---- Layouts des Dialogs (Foto-Katalog): Raster, Listen mit Aufzählung, Spaltenrahmen, Bildliste, Perspektive, Konvergenz, Karten, Kreise ------
def _eintraege(pts) -> list[tuple[int, str, list[str], list[int]]]:
    """Oberste Ebene als Eintrag: [(Nr., Überschrift, Textzeilen (Aufzählungspunkte und Unterpunkte), [Nr. der Unterpunkte])]."""
    out = []
    for ni, t, kinder in gruppen(pts):
        kopf, *rest = t.split("\n")
        zeilen = [z.removeprefix(BULLET).strip() for z in rest]
        for _nj, k in kinder:
            zeilen += [z.removeprefix(BULLET).strip() for z in k.split("\n")]
        out.append((ni, kopf, zeilen, [nj for nj, _k in kinder]))
    return out


def _blockraster(z: _Lauf) -> None:
    """Layout Blockraster zeichnen."""
    n = len(z.pts)
    kw, kh = (z.b - 16 - 10) / 2, 64
    zl = -(-n // 2)
    z.flaeche(16 + zl * kh + (zl - 1) * 10)
    for i, (_e, t) in enumerate(z.pts):
        zeile, s = divmod(i, 2)
        allein = i == n - 1 and n % 2 == 1                                    # ein einzelner letzter Block steht mittig
        x = (z.b - kw) / 2 if allein else 8 + s * (kw + 10)
        z.kasten(Rect(x, 8 + zeile * (kh + 10), kw, kh), t, z.bunt(i), 4, nr=i)


def _punktliste(z: _Lauf) -> None:
    """Layout Punktliste zeichnen."""
    es = _eintraege(z.pts)
    hoehen = [44 + 6 + max(1, len(zz)) * 17 for _ni, _k, zz, _c in es]
    z.flaeche(16 + sum(hoehen) + (len(es) - 1) * 12)
    y = 8.0
    for (ni, kopf, zeilen, kinder), h in zip(es, hoehen):
        z.kasten(Rect(8, y, z.b - 16, 44), kopf, z.bunt(ni), 4, nr=ni)
        feld = Rect(16, y + 48, z.b - 32, h - 48)
        z.zeilen(feld, zeilen, WEISS)
        z.merke_mehrere(kinder, feld)
        z.merke_punktfeld(ni, feld, False)
        y += h + 12


def _balkenliste(z: _Lauf) -> None:
    """Layout Balkenliste zeichnen."""
    es = _eintraege(z.pts)
    zh = 60
    z.flaeche(16 + len(es) * zh)
    for i, (ni, kopf, zeilen, kinder) in enumerate(es):
        y = 8 + i * zh
        c = z.bunt(i)
        rahmen = Rect(z.b * 0.34, y + 6, z.b * 0.66 - 8, zh - 14)
        z.rechteck(rahmen, *z.fuellen(heller(c, 185), rahmen))
        z.kasten(Rect(8, y, z.b * 0.5, zh - 6), kopf, c, 3, nr=ni)
        feld = Rect(z.b * 0.5 + 10, y + 8, z.b * 0.5 - 20, zh - 18)
        z.zeilen(feld, zeilen, heller(c, 185))
        z.merke_mehrere(kinder, feld)
        z.merke_punktfeld(ni, feld, False)


def _beschreibungsliste(z: _Lauf) -> None:
    """Layout Beschreibungsliste zeichnen."""
    es = _eintraege(z.pts)
    zh = 66
    z.flaeche(16 + len(es) * zh)
    for i, (ni, kopf, zeilen, kinder) in enumerate(es):
        y = 8 + i * zh
        c = z.bunt(i)
        rahmen = Rect(z.b * 0.36, y, z.b * 0.64 - 8, zh - 8)
        z.rechteck(rahmen, *z.fuellen(heller(c, 185), rahmen))
        z.kasten(Rect(8, y, z.b * 0.3, zh - 8), kopf, c, 3, nr=ni)
        feld = Rect(z.b * 0.36 + 10, y + 4, z.b * 0.64 - 28, zh - 16)
        z.zeilen(feld, zeilen, heller(c, 185))
        z.merke_mehrere(kinder, feld)
        z.merke_punktfeld(ni, feld, False)


def _spaltenrahmen(z: _Lauf) -> None:
    """Layout Spaltenrahmen zeichnen."""
    g = gruppen(z.pts)
    spalten = g[0][2] if g else []
    fuss = g[-1] if len(g) > 1 else None
    n = max(1, len(spalten))
    h = 300
    z.flaeche(h)
    c = z.bunt(0)
    rahmen = Rect(8, 8, z.b - 16, h - 16)
    z.rechteck(rahmen, *z.fuellen(heller(c, 185), rahmen))
    z.kasten(Rect(8, 8, z.b - 16, 52), g[0][1] if g else "", c, 0, nr=g[0][0] if g else None)
    z.kasten(Rect(8, h - 8 - 44, z.b - 16, 44), fuss[1] if fuss else "", c, 0, nr=fuss[0] if fuss else None)
    breite = (z.b - 16) / n
    for i, (nj, t) in enumerate(spalten):
        r = Rect(8 + i * breite, 60, breite, h - 16 - 52 - 44)
        z.rechteck(r, None, z.stift(dunkler(c, 125), STIFT_AUSWAHL))
        z.text(r.adjusted(4, 4, -4, -4), t, heller(c, 185))
        z.merke(nj, r)


def _bildliste(z: _Lauf) -> None:
    """Layout Bildliste zeichnen."""
    es = _eintraege(z.pts)
    zh = 80
    z.flaeche(16 + len(es) * zh)
    for i, (ni, kopf, zeilen, kinder) in enumerate(es):
        y = 8 + i * zh
        c = z.bunt(i)
        r = Rect(8, y, z.b - 16, zh - 8)
        z.rechteck(r, *z.fuellen(c, r))
        bild = Rect(16, y + 8, zh - 24, zh - 24)                             # Bildfeld: das Bild des Knotens, sonst der Platzhalter (Rahmen mit Sonne und Hügel)
        z.rechteck(bild, z.pinsel(WEISS), z.stift(dunkler(c, 150), STIFT_FEIN))
        z.merke_bildfeld(ni, bild)
        if not z.knotenbild(ni, bild):
            hell = z.pinsel(heller(c, 150))
            z.ellipse(bild.x + bild.width * 0.7, bild.y + bild.height * 0.3, bild.width * 0.1, bild.width * 0.1, hell, None)
            z.vieleck([(bild.x + 3, bild.bottom - 3), (bild.x + bild.width * 0.4, bild.y + bild.height * 0.45), (bild.right - 3, bild.bottom - 3)], hell, None)
        feld = Rect(bild.right + 12, y + 4, r.right - bild.right - 20, zh - 16)
        z.zeilen(feld, zeilen, c, kopf)
        z.merke(ni, r)
        z.merke_mehrere(kinder, r)
        z.merke_punktfeld(ni, feld, True)


def _perspektive(z: _Lauf) -> None:
    """Layout Perspektive zeichnen."""
    es = _eintraege(z.pts)
    n = len(es)
    h = 300
    z.flaeche(h)
    w = (z.b - 16 - (n - 1) * 8) / n
    for i, (ni, kopf, zeilen, kinder) in enumerate(es):
        x = 8 + i * (w + 8)
        c = z.bunt(i)
        poly = [(x, 8 + 36), (x + w, 8), (x + w, h - 8), (x, h - 8 - 36)]      # links niedriger: perspektivisch geneigt
        z.vieleck(poly, *z.fuellen(c, Rect(x, 8, w, h - 16)))
        feld = Rect(x + 6, 52, w - 12, h - 104)
        z.zeilen(feld, zeilen, c, kopf)
        z.merke(ni, Rect(x, 8, w, h - 16))
        z.merke_mehrere(kinder, Rect(x, 8, w, h - 16))
        z.merke_punktfeld(ni, feld, True)


def _konvergenz(z: _Lauf) -> None:
    """Layout Konvergenz zeichnen."""
    quellen, ziel = (z.pts[:-1], z.pts[-1]) if len(z.pts) > 1 else ([], z.pts[0])
    h = 320
    z.flaeche(h)
    mx, my, rad = z.b / 2, h - 8 - 52, 52.0
    n = len(quellen)
    boxen = []
    for i in range(n):
        t = 0.0 if n == 1 else -1 + 2 * i / (n - 1)
        boxen.append(Rect(mx + t * (z.b / 2 - 80) - 65, 12 + 60 * abs(t), 130, 62))
    for r in boxen:                                                            # Pfeile zuerst, die Kästen decken ihre Enden
        w = math.atan2(my - r.bottom, mx - r.center.x)
        z.pfeil((r.center.x, r.bottom + 3), (mx - (rad + 4) * math.cos(w), my - (rad + 4) * math.sin(w)), GRAU)
    for i, r in enumerate(boxen):
        z.kasten(r, quellen[i][1], z.bunt(i), 4, nr=i)
    z.kasten(Rect(mx - rad, my - rad, 2 * rad, 2 * rad), ziel[1], z.farbe(0 if not z.mehrfarbig else n), rad, nr=len(z.pts) - 1)


def _kartenprozess(z: _Lauf) -> None:
    """Layout Kartenprozess zeichnen."""
    je = 3
    zeilen = -(-len(z.pts) // je)
    n = min(len(z.pts), je)
    bw = (z.b - 16 - (n - 1) * 60 - 20) / n
    z.flaeche(16 + zeilen * 110 + 10)
    for i, (_e, t) in enumerate(z.pts):
        zeile, s = divmod(i, je)
        r = Rect(8 + s * (bw + 60) + 20, 8 + zeile * 110 + 20, bw, 70)
        c = z.bunt(i)
        for d in (2, 1):                                                       # zwei Karten dahinter, leicht versetzt
            karte = Rect(r.x - ABSTAND_STAPEL * d, r.y - ABSTAND_STAPEL * d, bw, HOEHE_STAPEL)
            z.pfad(_rund_ops(karte, RADIUS_KARTE), *z.fuellen(heller(c, 150 + 20 * d), karte))
        z.kasten(r, t, c, 4, nr=i)
        if i < len(z.pts) - 1 and s < je - 1:
            z.pfeil((r.right + 4, r.center.y), (r.right + 36, r.center.y), GRAU)


def _kreisbeziehung(z: _Lauf) -> None:
    """Layout Kreisbeziehung zeichnen."""
    h = 400
    z.flaeche(h)
    mx, my, rad = z.b / 2, h / 2, 120.0
    rest = z.pts[1:]
    n = len(rest)
    c0 = z.farbe(0)
    z.ellipse(mx, my, rad, rad, *z.fuellen(c0, Rect(mx - rad, my - rad, 2 * rad, 2 * rad)))
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        q = (mx + rad * math.cos(a), my + rad * math.sin(a))                  # die kleinen Kreise sitzen auf dem Rand des großen
        c = z.bunt(i + 1) if z.mehrfarbig else z.farbe(1)
        z.kasten(Rect(q[0] - 48, q[1] - 48, 96, 96), rest[i][1], (c[0], c[1], c[2], DECKKRAFT_KREIS), 48, nr=i + 1)
    mitte = Rect(mx - 60, my - 40, 120, 80)
    z.text(mitte, z.pts[0][1], c0)
    z.merke(0, mitte)


def _segmentzyklus(z: _Lauf) -> None:
    """Layout Segmentzyklus zeichnen."""
    n = len(z.pts)
    h = 360
    z.flaeche(h)
    mx, my, rad = z.b / 2, h / 2, 100.0
    kreis = Rect(mx - rad, my - rad, 2 * rad, 2 * rad)
    for i in range(n):
        c = z.bunt(i) if z.mehrfarbig else z.farbe(0 if i % 2 == 0 else 1)
        rand = _bogen(mx, my, rad, 90 - 360 * i / n, -360 / n)
        z.pfad([("M", mx, my)] + [("L", *q) for q in rand] + [("Z",)], *z.fuellen(c, kreis))
    z.ellipse(mx, my, 30, 30, z.pinsel(WEISS), z.stift(WEISS, STIFT_STARK))
    bogen = _bogen(mx, my, 16, 30, 290)
    z.pfad([("M", *bogen[0])] + [("L", *q) for q in bogen[1:]], None, z.stift(GRAU, STIFT_STARK))
    for i, (_e, t) in enumerate(z.pts):
        a = -math.pi / 2 + 2 * math.pi * (i + 0.5) / n
        c = z.bunt(i) if z.mehrfarbig else z.farbe(1)
        cx = min(max(mx + (rad + 95) * math.cos(a), 8 + 75), z.b - 8 - 75)
        cy = min(max(my + (rad + 30) * math.sin(a), 8 + 31), h - 8 - 31)
        z.kasten(Rect(cx - 75, cy - 31, 150, 62), t, heller(c, 160), 3, nr=i)


_ZEICHNER = {"Organigramm": _organigramm, "Hierarchie": _organigramm, "Liste": _liste, "Prozess": _prozess, "Zyklus": _zyklus, "Pyramide": _pyramide,
             "Spalten": _spalten, "Gruppen": _gruppenliste, "Matrix": _matrix, "Chevron": _chevron, "Radial": _radial,
             "Zielscheibe": _zielscheibe, "Trichter": _trichter, "Zeitachse": _zeitachse, "Stufen": _stufen,
             "Blockraster": _blockraster, "Punktliste": _punktliste, "Balkenliste": _balkenliste, "Beschreibungsliste": _beschreibungsliste,
             "Spaltenrahmen": _spaltenrahmen, "Bildliste": _bildliste, "Perspektive": _perspektive, "Konvergenz": _konvergenz,
             "Kartenprozess": _kartenprozess, "Kreisbeziehung": _kreisbeziehung, "Segmentzyklus": _segmentzyklus}


def _laufen(daten: dict, ziel: RenderTarget | None = None, rect: Rect | None = None, engine=None) -> _Lauf:
    """Das Layout der Daten durchlaufen: mit Ziel zeichnen, ohne nur messen."""
    z = _Lauf(daten, ziel, rect, engine)
    _ZEICHNER.get(daten.get("layout", "Liste"), _pyramide)(z)
    return z


# ---- Öffentlich ----------------------------------------------------------------------------------------------------------------------
def zeichne_smartart(b: RenderTarget, rect: Rect, daten: dict, engine=None) -> None:
    """Das SmartArt ``daten`` in ``rect`` zeichnen: sein natürliches Bild (``smartart_groesse``) auf ``rect`` gestreckt."""
    _laufen(daten, b, rect, engine)


def smartart_groesse(daten: dict) -> tuple[float, float]:
    """Natürliche Größe (Breite, Höhe) in ganzen Bildpunkten: Breite ``BREITE``, Höhe je Layout und Inhalt."""
    z = _laufen(daten)
    return float(int(z.b)), float(int(z.h))


def smartart_knoten(daten: dict) -> dict:
    """Die Rechtecke ``(x, y, b, h)`` in natürlichen Bildpunkten: ``knoten`` (id → Rechteck; ein Knoten ohne eigenes Rechteck bekommt das des
    Knotens davor, der erste das ganze Bild), ``bildfelder`` (id → Rechteck des Bildfelds), ``punktfelder`` (id → (Rechteck des Felds mit den
    Aufzählungspunkten, Überschrift steht mit im Feld)) und ``groesse`` (Breite, Höhe wie ``smartart_groesse``)."""
    z = _laufen(daten)
    b, h = float(int(z.b)), float(int(z.h))
    knoten, letzt = dict(z.knoten), (0.0, 0.0, b, h)
    for ident in z.ids:
        letzt = knoten.setdefault(ident, letzt)
    return {"knoten": knoten, "bildfelder": dict(z.bildfelder), "punktfelder": dict(z.punktfelder), "groesse": (b, h)}
