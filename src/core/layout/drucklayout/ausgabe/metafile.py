"""Windows-Metafiles (EMF und WMF) ohne Qt: die Datensätze für Linien, Rechtecke, Ellipsen, Pfade, Schrift und Bitmaps werden auf eine ``RenderTarget`` des Kerns gezeichnet.

Der Interpreter rechnet die Koordinaten selbst durch die Matrix des Metafiles (Weltumwandlung, Fenster → Ansicht, Zielrechteck) und zeichnet Pfade, Text und Bilder.
Unbekannte Datensätze werden übersprungen; ein Datensatz, der sich nicht lesen lässt, bricht das Bild nicht ab."""
from __future__ import annotations

import math
import struct

from core.geometrie import Point, Rect
from core.textsatz import FontSpec
from core.layout.drucklayout.ausgabe.backend import Style
from core.layout.drucklayout.ausgabe.bildeffekte import png_bytes
from core.layout.drucklayout.ausgabe.textpfad import gemeinsame_engine
from core.layout.drucklayout.ausgabe.bilddecoder import raster_dekodieren

_EMF_SIGNATUR = b" EMF"
_KOPF_BYTES = 88
_PLACEABLE = b"\xd7\xcd\xc6\x9a"
_KAPPA = 0.5522847498
MAX_SEITE_PX = 3000
_EINS = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def ist_emf(blob: bytes) -> bool:
    """Wahr, wenn die Daten die Kennung eines Enhanced Metafile (EMF) tragen."""
    return len(blob) >= 44 and blob[40:44] == _EMF_SIGNATUR


def ist_wmf(blob: bytes) -> bool:
    """Wahr, wenn die Daten ein Windows Metafile (WMF) sind, mit oder ohne Platzierungskopf."""
    if blob[:4] == _PLACEABLE:
        return True
    return len(blob) >= 18 and struct.unpack_from("<HH", blob, 0) in ((1, 9), (2, 9))


def _mal(m, a):
    """Matrix ``m`` nach ``a`` angewendet (zuerst ``a``, dann ``m``)."""
    return (m[0] * a[0] + m[2] * a[1], m[1] * a[0] + m[3] * a[1], m[0] * a[2] + m[2] * a[3], m[1] * a[2] + m[3] * a[3],
            m[0] * a[4] + m[2] * a[5] + m[4], m[1] * a[4] + m[3] * a[5] + m[5])


def _pt(m, x, y):
    """Punkt (x, y) mit der affinen Matrix ``m`` transformieren."""
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def _basis(ziel: Rect, grenzen: Rect, spiegel=(False, False)):
    """Zielrechteck ← logische Grenzen (und gegebenenfalls Spiegelung der Achsen)."""
    m = (1.0, 0.0, 0.0, 1.0, ziel.x, ziel.y)
    m = _mal(m, (ziel.width / grenzen.width, 0.0, 0.0, ziel.height / grenzen.height, 0.0, 0.0))
    m = _mal(m, (1.0, 0.0, 0.0, 1.0, -grenzen.x, -grenzen.y))
    if spiegel[0] or spiegel[1]:
        m = _mal(m, (1.0, 0.0, 0.0, 1.0, grenzen.x * 2 + grenzen.width if spiegel[0] else 0.0, grenzen.y * 2 + grenzen.height if spiegel[1] else 0.0))
        m = _mal(m, (-1.0 if spiegel[0] else 1.0, 0.0, 0.0, -1.0 if spiegel[1] else 1.0, 0.0, 0.0))
    return m


def _farbe(c: int) -> tuple:
    """Windows-Farbwert (BGR als Zahl) in ein RGBA-Tupel umwandeln."""
    return (c & 0xFF, (c >> 8) & 0xFF, (c >> 16) & 0xFF, 255)


class _Stift:
    """Zeichenstift des Metafiles: Farbe, Breite und ob er unsichtbar ist."""
    def __init__(self, farbe=(0, 0, 0, 255), breite: float = 1.0, aus: bool = False):
        """Stift mit Farbe und Breite anlegen; ``aus`` bedeutet kein Strich."""
        self.farbe, self.breite, self.aus = farbe, breite, aus


class _Pinsel:
    """Füllpinsel des Metafiles: Farbe und ob er unsichtbar ist."""
    def __init__(self, farbe=(255, 255, 255, 255), aus: bool = False):
        """Pinsel mit Füllfarbe anlegen; ``aus`` bedeutet keine Füllung."""
        self.farbe, self.aus = farbe, aus


class _Schrift:
    """Schrift des Metafiles: Name, Pixelgröße und Auszeichnung."""
    def __init__(self, name="Liberation Sans", px=12.0, fett=False, kursiv=False):
        """Schrift mit Name, Größe in Pixeln, fett und kursiv anlegen."""
        self.name, self.px, self.fett, self.kursiv = name, px, fett, kursiv


class _Zeichner:
    """Der Zustand des Zeichnens (Stift, Pinsel, Schrift, Matrix) und die Zeichenvorgänge auf der Fläche ``b``."""

    def __init__(self, b, engine, basis):
        """Zeichner mit Ausgabeziel ``b``, Textmessung ``engine`` und Basismatrix ``basis`` anlegen."""
        self.b, self.engine, self.basis = b, engine, basis
        self.stift, self.pinsel, self.schrift = _Stift(), _Pinsel(), _Schrift()
        self.textfarbe = (0, 0, 0, 255)
        self.welt, self.seite = _EINS, _EINS
        self.klemmen = 0                                           # so oft hat dieser Zeichner ``push_state`` für Ausschnitte benutzt
        self.stapel: list = []

    # ---- Matrix und Ausgabe ----
    def m(self):
        """Gesamte Matrix aus Basis, Seitenabbildung und Weltmatrix."""
        return _mal(self.basis, _mal(self.seite, self.welt))

    def _ops(self, ops: list) -> list:
        """Pfadbefehle mit der Gesamtmatrix in Zielkoordinaten umrechnen."""
        m = self.m()
        aus = []
        for op in ops:
            if op[0] == "Z":
                aus.append(op)
            else:
                pts = []
                for i in range(1, len(op), 2):
                    pts += list(_pt(m, op[i], op[i + 1]))
                aus.append((op[0],) + tuple(pts))
        return aus

    def _stil(self, gefuellt: bool, gestrichelt: bool = True) -> Style | None:
        """Zeichenstil aus Stift und Pinsel bilden; ``None``, wenn weder Strich noch Füllung sichtbar sind."""
        m = self.m()
        massstab = math.sqrt(abs(m[0] * m[3] - m[1] * m[2])) or 1.0
        strich = (not self.stift.aus) and gestrichelt
        fuell = gefuellt and not self.pinsel.aus
        if not strich and not fuell:
            return None
        return Style(color=self.pinsel.farbe if fuell else self.stift.farbe, width=max(0.0, self.stift.breite * massstab) if strich else 0.0, filled=fuell,
                     outline=self.stift.farbe if (strich and fuell) else None, join="miter")

    def zeichne(self, ops: list, gefuellt: bool = True, gestrichelt: bool = True, oben: bool = False) -> None:
        """Pfad mit aktuellem Stift und Pinsel auf das Ausgabeziel zeichnen."""
        stil = self._stil(gefuellt, gestrichelt)
        if stil is not None and ops:
            self.b.draw_path(self._ops(ops), stil, True, False)

    def ausschnitt(self, x0: float, y0: float, x1: float, y1: float) -> None:
        """Rechteckiger Ausschnitt in logischen Koordinaten (im Rechteck der abgebildeten Eckpunkte)."""
        m = self.m()
        pts = [_pt(m, x0, y0), _pt(m, x1, y0), _pt(m, x1, y1), _pt(m, x0, y1)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.b.push_state(clip=Rect(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)))
        self.klemmen += 1

    def sichern(self, extra=()) -> None:
        """Zeichenzustand (Stift, Pinsel, Schrift, Matrizen) auf den Stapel legen."""
        self.stapel.append((self.stift, self.pinsel, self.schrift, self.textfarbe, self.klemmen, self.welt, self.seite) + tuple(extra))

    def wiederherstellen(self):
        """Zuletzt gesicherten Zeichenzustand wiederherstellen und überzählige Ausschnitte zurücknehmen."""
        if not self.stapel:
            return None
        s = self.stapel.pop()
        self.stift, self.pinsel, self.schrift, self.textfarbe, klemmen, self.welt, self.seite = s[:7]
        while self.klemmen > klemmen:
            self.b.pop_state()
            self.klemmen -= 1
        return s[7:]

    def abschliessen(self) -> None:
        """Alle noch offenen Ausschnitte schließen."""
        while self.klemmen > 0:
            self.b.pop_state()
            self.klemmen -= 1

    def text(self, t: str, x: float, y: float, grundlinie_versatz: float = 0.0) -> None:
        """Text ``t`` an der Position (x, y) mit der aktuellen Schrift und Textfarbe zeichnen."""
        if not t:
            return
        m = self.m()
        massstab = math.sqrt(abs(m[0] * m[3] - m[1] * m[2])) or 1.0
        px = max(1.0, self.schrift.px * massstab)
        font = FontSpec(self.schrift.name or "Liberation Sans", px * 72.0 / 96.0, 700 if self.schrift.fett else 400, self.schrift.kursiv)
        if grundlinie_versatz:
            y = y + self.engine.font_metrics(FontSpec(font.family, self.schrift.px * 72.0 / 96.0, font.weight, font.italic)).ascent
        ax, ay = _pt(m, x, y)
        self.b.draw_text(t, Point(ax, ay), font, Style(color=self.textfarbe))

    def bild(self, datei: bytes, x: float, y: float, breite: float, hoehe: float) -> None:
        """Rasterbild in das angegebene Rechteck zeichnen; nicht dekodierbare Bilder werden übergangen."""
        erg = raster_dekodieren(datei)
        if erg is None:
            return
        m = self.m()
        a, c = _pt(m, x, y), _pt(m, x + breite, y + hoehe)
        self.b.draw_image(png_bytes(erg[0], erg[1], erg[2]), Rect(min(a[0], c[0]), min(a[1], c[1]), abs(c[0] - a[0]), abs(c[1] - a[1])), smooth=True)


# ---- Pfade ----------------------------------------------------------------------------------------------------------------
def _rechteck_ops(x, y, w, h):
    """Pfadbefehle für ein Rechteck."""
    return [("M", x, y), ("L", x + w, y), ("L", x + w, y + h), ("L", x, y + h), ("Z",)]


def _ellipse_ops(x, y, w, h):
    """Pfadbefehle für eine Ellipse aus vier Bézierkurven."""
    cx, cy, rx, ry = x + w / 2, y + h / 2, w / 2, h / 2
    kx, ky = rx * _KAPPA, ry * _KAPPA
    return [("M", cx + rx, cy), ("C", cx + rx, cy + ky, cx + kx, cy + ry, cx, cy + ry), ("C", cx - kx, cy + ry, cx - rx, cy + ky, cx - rx, cy),
            ("C", cx - rx, cy - ky, cx - kx, cy - ry, cx, cy - ry), ("C", cx + kx, cy - ry, cx + rx, cy - ky, cx + rx, cy), ("Z",)]


def _rund_ops(x, y, w, h, rx, ry):
    """Pfadbefehle für ein Rechteck mit abgerundeten Ecken (Radien ``rx``, ``ry``)."""
    rx, ry = min(rx, w / 2), min(ry, h / 2)
    kx, ky = rx * _KAPPA, ry * _KAPPA
    r, b = x + w, y + h
    return [("M", x + rx, y), ("L", r - rx, y), ("C", r - rx + kx, y, r, y + ry - ky, r, y + ry), ("L", r, b - ry), ("C", r, b - ry + ky, r - rx + kx, b, r - rx, b),
            ("L", x + rx, b), ("C", x + rx - kx, b, x, b - ry + ky, x, b - ry), ("L", x, y + ry), ("C", x, y + ry - ky, x + rx - kx, y, x + rx, y), ("Z",)]


def _poly_ops(punkte, geschlossen):
    """Pfadbefehle für einen Linienzug, auf Wunsch geschlossen."""
    if not punkte:
        return []
    return [("M", *punkte[0])] + [("L", *q) for q in punkte[1:]] + ([("Z",)] if geschlossen else [])


def _norm(l, t, r, u):
    """Zwei Eckpunkte in (x, y, Breite, Höhe) mit nicht negativen Maßen umrechnen."""
    return min(l, r), min(t, u), abs(r - l), abs(u - t)


# ---- EMF ------------------------------------------------------------------------------------------------------------------
def _rechteck(b: bytes, off: int) -> Rect:
    """Rechteck aus vier Ganzzahlen (links, oben, rechts, unten) ab ``off`` lesen."""
    l, t, r, u = struct.unpack_from("<iiii", b, off)
    return Rect(l, t, r - l, u - t)


def emf_kopf(blob: bytes):
    """Grenzen und Bildrahmen aus dem EMF-Kopf lesen; ``None``, wenn die Daten kein gültiges EMF sind."""
    if not ist_emf(blob) or len(blob) < _KOPF_BYTES:
        return None
    grenzen, rahmen = _rechteck(blob, 8), _rechteck(blob, 24)
    return (grenzen, rahmen) if grenzen.width > 0 and grenzen.height > 0 else None


def masse_px(blob: bytes):
    """Die Größe, die das Metafile auf dem Blatt haben soll (96 dpi), aus Rahmen (EMF) bzw. Platzhalterkopf (WMF); sonst ``None``."""
    kopf = emf_kopf(blob)
    if kopf is not None and kopf[1].width > 0 and kopf[1].height > 0:
        return kopf[1].width / 2540 * 96, kopf[1].height / 2540 * 96
    if blob[:4] == _PLACEABLE and len(blob) >= 22:
        links, oben, rechts, unten = struct.unpack_from("<hhhh", blob, 6)
        einheiten = struct.unpack_from("<H", blob, 14)[0] or 1440
        if rechts > links and unten > oben:
            return (rechts - links) / einheiten * 96, (unten - oben) / einheiten * 96
    return None


def begrenzt(breite: float, hoehe: float) -> tuple[int, int]:
    """Pixelgröße so verkleinern, dass die längere Seite ``MAX_SEITE_PX`` nicht überschreitet."""
    f = min(1.0, MAX_SEITE_PX / max(breite, hoehe, 1.0))
    return max(1, round(breite * f)), max(1, round(hoehe * f))


def emf_zeichnen(blob: bytes, b, ziel: Rect, engine=None) -> bool:
    """Das EMF als Vektorzeichnung in ``ziel`` auf ``b`` zeichnen (nichts außerhalb). ``False``, wenn es kein lesbares EMF ist."""
    kopf = emf_kopf(blob)
    if kopf is None:
        return False
    if engine is None:
        engine = gemeinsame_engine()
    b.push_state(clip=ziel)
    z = _Zeichner(b, engine, _basis(ziel, kopf[0]))
    try:
        _emf(blob, z)
    except (struct.error, IndexError, ValueError, OverflowError):
        pass
    finally:
        z.abschliessen()
        b.pop_state()
    return True


class _EmfLauf:
    """Der Lauf über die Datensätze eines EMF: die Daten, der Zeichner und der Zustand zwischen den Datensätzen
    (offener Pfad, aktuelle Position, Abbildung Fenster → Ansicht, angelegte Objekte)."""

    def __init__(self, b: bytes, z: _Zeichner) -> None:
        """EMF-Abspielzustand für die Daten ``b`` mit Zeichner ``z`` anlegen."""
        self.b, self.z = b, z
        self.pfad: list | None = None
        self.pos = (0.0, 0.0)
        self.modus, self.fenster, self.ansicht = 1, [0.0, 0.0, 1.0, 1.0], [0.0, 0.0, 1.0, 1.0]
        self.objekte: dict = {}

    def abbilden(self) -> None:
        """Seitenmatrix aus Abbildungsmodus, Fenster und Ansicht berechnen."""
        z, modus, fenster, ansicht = self.z, self.modus, self.fenster, self.ansicht
        z.seite = _EINS
        if modus in (7, 8) and fenster[2] and fenster[3] and ansicht[2] and ansicht[3]:
            m = (1.0, 0.0, 0.0, 1.0, ansicht[0], ansicht[1])
            m = _mal(m, (ansicht[2] / fenster[2], 0.0, 0.0, ansicht[3] / fenster[3], 0.0, 0.0))
            m = _mal(m, (1.0, 0.0, 0.0, 1.0, -fenster[0], -fenster[1]))
            z.seite = m

    def aufnehmen(self, ops: list, gefuellt: bool = True, gestrichelt: bool = True) -> None:
        """In den offenen Pfad aufnehmen (noch nicht gezeichnet) oder gleich zeichnen."""
        if self.pfad is not None:
            self.pfad.extend(ops)
        else:
            self.z.zeichne(ops, gefuellt, gestrichelt)

    def satz(self, typ: int, d: int) -> None:
        """Einen Datensatz ausführen (``d``: Beginn des Datensatzes); unbekannte Datensätze bleiben ohne Wirkung."""
        if typ in (27, 54):                                   # MOVETOEX, LINETO
            self.linie(typ, d)
        elif typ in (37, 40):                                 # SELECTOBJECT, DELETEOBJECT
            self.objekt_waehlen(typ, d)
        elif typ in (38, 95, 39, 82):                         # CREATEPEN, EXTCREATEPEN, CREATEBRUSHINDIRECT, EXTCREATEFONTINDIRECTW
            self.objekt_anlegen(typ, d)
        elif typ == 24:                                       # SETTEXTCOLOR
            self.z.textfarbe = _farbe(struct.unpack_from("<I", self.b, d + 8)[0])
        elif typ in (43, 42, 44):                             # RECTANGLE, ELLIPSE, ROUNDRECT
            self.form(typ, d)
        elif typ in (2, 3, 4, 5, 6, 85, 86, 87, 88, 89):      # POLYBEZIER, POLYGON, POLYLINE (und …TO, 16-Bit-Varianten)
            self.polygon(typ, d)
        elif typ in (59, 61, 60, 62, 63, 64):                 # BEGINPATH, CLOSEFIGURE, ENDPATH, FILLPATH, STROKEANDFILLPATH, STROKEPATH
            self.pfad_satz(typ)
        elif typ in (30, 33, 34):                             # INTERSECTCLIPRECT, SAVEDC, RESTOREDC
            self.zustand(typ, d)
        elif typ in (17, 9, 10, 11, 12, 35, 36):              # SETMAPMODE, Fenster und Ansicht, Weltumwandlung
            self.abbildung(typ, d)
        elif typ in (7, 8, 90, 91):                           # POLYPOLYLINE, POLYPOLYGON (32 und 16 Bit)
            self.polypolygon(typ, d)
        elif typ == 84:                                       # EXTTEXTOUTW
            self.text(d)
        elif typ in (76, 81):                                 # BITBLT und STRETCHDIBITS mit eingebetteter Bitmap
            self.bitmap(typ, d)

    def linie(self, typ: int, d: int) -> None:
        """Linien- und Bewegungsdatensätze (MOVETO, LINETO) verarbeiten."""
        x, y = struct.unpack_from("<ii", self.b, d + 8)
        if typ == 27:
            if self.pfad is not None:
                self.pfad.append(("M", x, y))
        else:
            if self.pfad is not None:
                self.pfad.append(("L", x, y))
            else:
                self.z.zeichne([("M", *self.pos), ("L", x, y)], False, True)
        self.pos = (float(x), float(y))

    def objekt_waehlen(self, typ: int, d: int) -> None:
        """Gezeichnetes Objekt (Stift, Pinsel, Schrift) auswählen oder löschen."""
        z, objekte = self.z, self.objekte
        if typ == 40:                                         # DELETEOBJECT
            objekte.pop(struct.unpack_from("<I", self.b, d + 8)[0], None)
            return
        h = struct.unpack_from("<I", self.b, d + 8)[0]
        obj = {0x80000000: _Pinsel(), 0x80000004: _Pinsel(aus=True), 0x80000008: _Stift(), 0x80000006: _Stift(aus=True)}.get(h) if h & 0x80000000 else objekte.get(h)
        if isinstance(obj, _Stift):
            z.stift = obj
        elif isinstance(obj, _Pinsel):
            z.pinsel = obj
        elif isinstance(obj, _Schrift):
            z.schrift = obj

    def objekt_anlegen(self, typ: int, d: int) -> None:
        """Stift, Pinsel oder Schrift aus einem Datensatz anlegen und unter seinem Handle ablegen."""
        b, objekte = self.b, self.objekte
        if typ == 38:                                         # CREATEPEN
            h, stil, breite, _x, farbe = struct.unpack_from("<IIiiI", b, d + 8)
            objekte[h] = _Stift(aus=True) if stil == 5 else _Stift(_farbe(farbe), max(0, breite) or 1)
        elif typ == 95:                                       # EXTCREATEPEN
            h = struct.unpack_from("<I", b, d + 8)[0]
            stil, breite, _pinsel, farbe = struct.unpack_from("<IIII", b, d + 28)
            objekte[h] = _Stift(aus=True) if stil == 5 else _Stift(_farbe(farbe), max(1, breite) or 1)
        elif typ == 39:                                       # CREATEBRUSHINDIRECT
            h, stil, farbe, _hatch = struct.unpack_from("<IIII", b, d + 8)
            objekte[h] = _Pinsel(aus=True) if stil == 1 else _Pinsel(_farbe(farbe))
        else:                                                 # EXTCREATEFONTINDIRECTW
            h = struct.unpack_from("<I", b, d + 8)[0]
            hoehe, _breite, _esc, _ori, gewicht = struct.unpack_from("<iiiii", b, d + 12)
            kursiv = b[d + 12 + 20]
            name = b[d + 12 + 28:d + 12 + 28 + 64].decode("utf-16-le", "ignore").split("\x00")[0]
            objekte[h] = _Schrift(name or "Liberation Sans", max(1, abs(hoehe)) if hoehe else 12.0, gewicht >= 600, bool(kursiv))

    def form(self, typ: int, d: int) -> None:
        """Rechteck, Ellipse und abgerundetes Rechteck zeichnen."""
        r = _rechteck(self.b, d + 8)
        if typ == 43:                                         # RECTANGLE
            self.aufnehmen(_rechteck_ops(r.x, r.y, r.width, r.height)) if self.pfad is None else None
        elif typ == 42:                                       # ELLIPSE
            self.aufnehmen(_ellipse_ops(r.x, r.y, r.width, r.height)) if self.pfad is None else None
        else:                                                 # ROUNDRECT
            bw, bh = struct.unpack_from("<ii", self.b, d + 24)
            self.aufnehmen(_rund_ops(r.x, r.y, r.width, r.height, bw / 2 or 1, bh / 2 or 1)) if self.pfad is None else None

    def polygon(self, typ: int, d: int) -> None:
        """Polygon, Linienzug und Bézierkurve aus einem Datensatz zeichnen oder in den offenen Pfad aufnehmen."""
        b, z, pfad = self.b, self.z, self.pfad
        wide = typ < 85
        n = struct.unpack_from("<I", b, d + 24)[0]
        fmt = "<ii" if wide else "<hh"
        punkte = [struct.unpack_from(fmt, b, d + 28 + i * (8 if wide else 4)) for i in range(n)]
        punkte = [(float(x), float(y)) for x, y in punkte]
        if typ in (5, 6, 88, 89):                             # …TO: ab der aktuellen Position
            punkte = [self.pos] + punkte
        if typ in (2, 5, 85, 88):                             # POLYBEZIER: Anfangspunkt, dann je drei Punkte
            if len(punkte) >= 4:
                ops = ([("M", *punkte[0])] if pfad is None or not pfad else []) + [("C", *punkte[i], *punkte[i + 1], *punkte[i + 2]) for i in range(1, len(punkte) - 2, 3)]
                if pfad is not None:
                    pfad.extend(ops)
                else:
                    z.zeichne(ops, False, True)
        else:
            geschl = typ in (3, 86)
            ops = _poly_ops(punkte, geschl)
            if pfad is not None:
                pfad.extend(ops)
            else:
                z.zeichne(ops, geschl, True)
        if punkte:
            self.pos = punkte[-1]

    def pfad_satz(self, typ: int) -> None:
        """Pfadklammern (BEGINPATH, CLOSEFIGURE, ENDPATH, Füllen, Strichen) verarbeiten."""
        z = self.z
        if typ == 59:                                         # BEGINPATH
            self.pfad = [("M", *self.pos)]
        elif typ == 61:                                       # CLOSEFIGURE
            if self.pfad is not None:
                self.pfad.append(("Z",))
        elif typ in (62, 63, 64):                             # FILLPATH, STROKEANDFILLPATH, STROKEPATH
            if self.pfad is not None:
                gefuellt, gestrichelt = typ in (62, 63), typ in (63, 64)
                stil = z._stil(gefuellt, gestrichelt)
                if stil is not None:
                    z.b.draw_path(z._ops(self.pfad), stil, True, False)
            self.pfad = None

    def zustand(self, typ: int, d: int) -> None:
        """Zustandsdatensätze (Ausschnitt, Sichern und Wiederherstellen, Farben, Weltmatrix) verarbeiten."""
        z = self.z
        if typ == 30:                                         # INTERSECTCLIPRECT
            r = _rechteck(self.b, d + 8)
            z.ausschnitt(r.x, r.y, r.x + r.width, r.y + r.height)
        elif typ == 33:                                       # SAVEDC
            z.sichern((self.pos,))
        else:                                                 # RESTOREDC
            rest = z.wiederherstellen()
            if rest:
                self.pos = rest[0]

    def abbildung(self, typ: int, d: int) -> None:
        """Abbildungsmodus, Fenster und Ansicht setzen und die Seitenmatrix neu berechnen."""
        b, z = self.b, self.z
        if typ == 17:                                         # SETMAPMODE
            self.modus = struct.unpack_from("<I", b, d + 8)[0]
        elif typ in (9, 10, 11, 12):                          # SETWINDOWEXTEX, SETWINDOWORGEX, SETVIEWPORTEXTEX, SETVIEWPORTORGEX
            x, y = struct.unpack_from("<ii", b, d + 8)
            ziel = self.fenster if typ in (9, 10) else self.ansicht
            if typ in (9, 11):
                ziel[2], ziel[3] = x, y
            else:
                ziel[0], ziel[1] = x, y
        else:                                                 # SETWORLDTRANSFORM, MODIFYWORLDTRANSFORM
            m11, m12, m21, m22, dx, dy = struct.unpack_from("<6f", b, d + 8)
            m = (m11, m12, m21, m22, dx, dy)
            mod = 4 if typ == 35 else struct.unpack_from("<I", b, d + 32)[0]
            z.welt = _EINS if mod == 1 else _mal(z.welt, m) if mod == 2 else _mal(m, z.welt) if mod == 3 else m
        self.abbilden()

    def polypolygon(self, typ: int, d: int) -> None:
        """Mehrteilige Polygone und Polylinien als einen Pfad zeichnen."""
        b = self.b
        geschl, breit = typ in (8, 91), typ < 90
        teile, gesamt = struct.unpack_from("<II", b, d + 24)
        if teile > 65536 or gesamt > 1_000_000:
            raise ValueError
        zaehler = struct.unpack_from("<%dI" % teile, b, d + 32)
        ab, gross, i, ops = d + 32 + 4 * teile, 8 if breit else 4, 0, []
        for n in zaehler:
            pts = [tuple(float(v) for v in struct.unpack_from("<ii" if breit else "<hh", b, ab + (i + j) * gross)) for j in range(n)]
            i += n
            ops += _poly_ops(pts, geschl)
        if self.pfad is not None:
            self.pfad.extend(ops)
        else:
            self.z.zeichne(ops, geschl, True)

    def text(self, d: int) -> None:
        """Unicode-Text eines EMF-Datensatzes zeichnen."""
        b = self.b
        refx, refy, zeichen, text_off = struct.unpack_from("<iiII", b, d + 36)
        if zeichen and text_off > 0:
            self.z.text(b[d + text_off:d + text_off + zeichen * 2].decode("utf-16-le", "ignore"), refx, refy)

    def bitmap(self, typ: int, d: int) -> None:
        """Eingebettetes Rasterbild eines EMF-Datensatzes zeichnen."""
        b = self.b
        if typ == 81:
            x, y = struct.unpack_from("<ii", b, d + 24)
            bmi_off, bmi_len, bits_off, bits_len = struct.unpack_from("<IIII", b, d + 48)
            breite, hoehe = struct.unpack_from("<ii", b, d + 72)
        else:
            x, y, breite, hoehe = struct.unpack_from("<iiii", b, d + 24)
            bmi_off, bmi_len, bits_off, bits_len = struct.unpack_from("<IIII", b, d + 84)
        if bmi_len and bits_len:
            kopf, bits = b[d + bmi_off:d + bmi_off + bmi_len], b[d + bits_off:d + bits_off + bits_len]
            self.z.bild(b"BM" + struct.pack("<IHHI", 14 + len(kopf) + len(bits), 0, 0, 14 + len(kopf)) + kopf + bits, x, y, breite, hoehe)


def _emf(b: bytes, z: _Zeichner) -> None:
    """Alle Datensätze eines EMF der Reihe nach abspielen."""
    lauf = _EmfLauf(b, z)
    off = 0
    while off + 8 <= len(b):
        typ, groesse = struct.unpack_from("<II", b, off)
        if groesse < 8 or off + groesse > len(b):
            break
        if typ == 14:                                             # EOF
            break
        try:
            lauf.satz(typ, off)
        except (struct.error, IndexError, ValueError, OverflowError):
            pass                                                  # ein nicht lesbarer Befehl wird übersprungen, die übrigen werden gezeichnet
        off += groesse


# ---- WMF ------------------------------------------------------------------------------------------------------------------
def _wmf_fenster(b: bytes, off: int):
    """Fensterursprung und -ausdehnung eines WMF aus seinen Datensätzen ermitteln."""
    org, ext = (0, 0), None
    while off + 6 <= len(b):
        groesse, fn = struct.unpack_from("<IH", b, off)
        if groesse < 3 or off + groesse * 2 > len(b) or fn == 0:
            break
        if fn == 0x020B and groesse >= 5:
            org = struct.unpack_from("<hh", b, off + 6)[::-1]
        elif fn == 0x020C and groesse >= 5:
            ext = struct.unpack_from("<hh", b, off + 6)[::-1]
        off += groesse * 2
    if ext is None or not ext[0] or not ext[1]:
        return None, (False, False)
    r = Rect(org[0], org[1], ext[0], ext[1])
    r = Rect(min(r.x, r.x + r.width), min(r.y, r.y + r.height), abs(r.width), abs(r.height))
    return r, (ext[0] < 0, ext[1] < 0)


def wmf_kopf(blob: bytes):
    """(Logische Grenzen, Beginn der Datensätze, Größe in px bei 96 dpi, Spiegelung waagerecht/senkrecht)."""
    if not ist_wmf(blob) or len(blob) < 40:
        return None
    start = 22 + 18 if blob[:4] == _PLACEABLE else 18
    fenster, spiegel = _wmf_fenster(blob, start)
    if blob[:4] == _PLACEABLE:
        links, oben, rechts, unten = struct.unpack_from("<hhhh", blob, 6)
        einheiten = struct.unpack_from("<H", blob, 14)[0] or 1440
        if rechts > links and unten > oben:
            return fenster or Rect(links, oben, rechts - links, unten - oben), start, ((rechts - links) / einheiten * 96, (unten - oben) / einheiten * 96), spiegel
    return fenster or Rect(0, 0, 1000, 1000), start, (400.0, 400.0), spiegel


def wmf_zeichnen(blob: bytes, b, ziel: Rect, engine=None) -> bool:
    """Das WMF als Vektorzeichnung in ``ziel`` auf ``b`` zeichnen. ``False``, wenn es kein lesbares WMF ist."""
    kopf = wmf_kopf(blob)
    if kopf is None:
        return False
    grenzen, start, _mass, spiegel = kopf
    if engine is None:
        engine = gemeinsame_engine()
    b.push_state(clip=ziel)
    z = _Zeichner(b, engine, _basis(ziel, grenzen, spiegel))
    try:
        _wmf(blob, start, z)
    except (struct.error, IndexError, ValueError, OverflowError):
        pass
    finally:
        z.abschliessen()
        b.pop_state()
    return True


class _WmfLauf:
    """Der Lauf über die Datensätze eines WMF: die Daten, der Zeichner und der Zustand zwischen den Datensätzen
    (Objekttabelle, Textausrichtung, aktuelle Position)."""

    def __init__(self, b: bytes, z: _Zeichner) -> None:
        """WMF-Abspielzustand für die Daten ``b`` mit Zeichner ``z`` anlegen."""
        self.b, self.z = b, z
        self.objekte: list = []
        self.ausrichtung = 0
        self.pos = (0.0, 0.0)

    def stock(self, idx: int):
        """Vordefiniertes Standardobjekt (Pinsel oder Stift) zum Index liefern."""
        return {0: _Pinsel(), 4: _Pinsel(aus=True), 8: _Stift(), 6: _Stift(aus=True)}.get(idx)

    def ablegen(self, obj) -> None:
        """Objekt im ersten freien Platz der Objekttabelle ablegen."""
        objekte = self.objekte
        for i, alt in enumerate(objekte):
            if alt is None:
                objekte[i] = obj
                return
        objekte.append(obj)

    def worte(self, o: int, n: int) -> list:
        """``n`` vorzeichenbehaftete 16-Bit-Zahlen ab Offset ``o`` lesen."""
        return list(struct.unpack_from("<%dh" % n, self.b, o))

    def satz(self, fn: int, d: int) -> None:
        """Einen Datensatz ausführen (``d``: Beginn seiner Parameter); unbekannte Datensätze bleiben ohne Wirkung."""
        if fn in (0x020B, 0x020C):
            pass
        elif fn in (0x0418, 0x0416, 0x061D, 0x041B):          # ELLIPSE, INTERSECTCLIPRECT, ROUNDRECT, RECTANGLE
            self.rechteckform(fn, d)
        elif fn in (0x0538, 0x0324, 0x0325):                  # POLYPOLYGON, POLYGON, POLYLINE
            self.polygon(fn, d)
        elif fn in (0x0214, 0x0213):                          # MOVETO, LINETO
            self.linie(fn, d)
        elif fn in (0x012D, 0x01F0):                          # SELECTOBJECT, DELETEOBJECT
            self.objekt_waehlen(fn, d)
        elif fn in (0x02FA, 0x02FC, 0x02FB):                  # CREATEPENINDIRECT, CREATEBRUSHINDIRECT, CREATEFONTINDIRECT
            self.objekt_anlegen(fn, d)
        elif fn in (0x0209, 0x012E, 0x001E, 0x0127):          # SETTEXTCOLOR, SETTEXTALIGN, SAVEDC, RESTOREDC
            self.zustand(fn, d)
        elif fn in (0x0A32, 0x0521):                          # EXTTEXTOUT, TEXTOUT
            self.text(fn, d)
        elif fn == 0x0F43:                                    # STRETCHDIB
            self.bitmap(d)

    def rechteckform(self, fn: int, d: int) -> None:
        """Rechteck, Ellipse und abgerundetes Rechteck eines WMF zeichnen."""
        z = self.z
        if fn == 0x061D:                                      # ROUNDRECT
            eh, ew, u, r_, o, l = self.worte(d, 6)
            x, y, w, h = _norm(l, o, r_, u)
            z.zeichne(_rund_ops(x, y, w, h, ew / 2 or 1, eh / 2 or 1))
            return
        u, r_, o, l = self.worte(d, 4)
        x, y, w, h = _norm(l, o, r_, u)
        if fn == 0x0418:                                      # ELLIPSE
            z.zeichne(_ellipse_ops(x, y, w, h))
        elif fn == 0x0416:                                    # INTERSECTCLIPRECT
            z.ausschnitt(x, y, x + w, y + h)
        else:                                                 # RECTANGLE
            z.zeichne(_rechteck_ops(x, y, w, h))

    def polygon(self, fn: int, d: int) -> None:
        """Polygon, Polylinie und mehrteilige Polygone eines WMF zeichnen."""
        b = self.b
        if fn == 0x0538:                                      # POLYPOLYGON
            n = self.worte(d, 1)[0]
            zaehler = self.worte(d + 2, n)
            ab, ops = d + 2 + 2 * n, []
            for c in zaehler:
                pts = [tuple(float(v) for v in struct.unpack_from("<hh", b, ab + j * 4)) for j in range(c)]
                ab += c * 4
                ops += _poly_ops(pts, True)
            self.z.zeichne(ops)
        else:                                                 # POLYGON, POLYLINE
            n = self.worte(d, 1)[0]
            pts = [tuple(float(v) for v in self.worte(d + 2 + i * 4, 2)) for i in range(n)]
            self.z.zeichne(_poly_ops(pts, fn == 0x0324), fn == 0x0324, True)

    def linie(self, fn: int, d: int) -> None:
        """MOVETO und LINETO eines WMF verarbeiten."""
        y, x = self.worte(d, 2)                               # (y, x)
        if fn == 0x0213:                                      # LINETO
            self.z.zeichne([("M", *self.pos), ("L", x, y)], False, True)
        self.pos = (float(x), float(y))

    def objekt_waehlen(self, fn: int, d: int) -> None:
        """Objekt aus der Tabelle auswählen oder löschen."""
        z, objekte = self.z, self.objekte
        idx = struct.unpack_from("<H", self.b, d)[0]
        if fn == 0x01F0:                                      # DELETEOBJECT
            if idx < len(objekte):
                objekte[idx] = None
            return
        obj = self.stock(idx & 0x7FFF) if idx & 0x8000 else (objekte[idx] if idx < len(objekte) else None)
        if isinstance(obj, _Stift):
            z.stift = obj
        elif isinstance(obj, _Pinsel):
            z.pinsel = obj
        elif isinstance(obj, _Schrift):
            z.schrift = obj

    def objekt_anlegen(self, fn: int, d: int) -> None:
        """Stift, Pinsel oder Schrift eines WMF anlegen und in der Tabelle ablegen."""
        b = self.b
        if fn == 0x02FA:                                      # CREATEPENINDIRECT
            stil = struct.unpack_from("<H", b, d)[0]
            breite = struct.unpack_from("<h", b, d + 2)[0]
            farbe = struct.unpack_from("<I", b, d + 6)[0]
            self.ablegen(_Stift(aus=True) if stil == 5 else _Stift(_farbe(farbe), max(1, breite) or 1))
        elif fn == 0x02FC:                                    # CREATEBRUSHINDIRECT
            stil = struct.unpack_from("<H", b, d)[0]
            farbe = struct.unpack_from("<I", b, d + 2)[0]
            self.ablegen(_Pinsel(aus=True) if stil == 1 else _Pinsel(_farbe(farbe)))
        else:                                                 # CREATEFONTINDIRECT
            hoehe, _b, _e, _o, gewicht = struct.unpack_from("<hhhhh", b, d)
            kursiv = b[d + 10]
            name = b[d + 18:d + 18 + 32].split(b"\x00")[0].decode("cp1252", "ignore")
            self.ablegen(_Schrift(name or "Liberation Sans", max(1, abs(hoehe)) if hoehe else 12.0, gewicht >= 600, bool(kursiv)))

    def zustand(self, fn: int, d: int) -> None:
        """Zustandsdatensätze eines WMF (Textfarbe, Ausrichtung, Fenster, Sichern) verarbeiten."""
        z = self.z
        if fn == 0x0209:                                      # SETTEXTCOLOR
            z.textfarbe = _farbe(struct.unpack_from("<I", self.b, d)[0])
        elif fn == 0x012E:                                    # SETTEXTALIGN
            self.ausrichtung = struct.unpack_from("<H", self.b, d)[0]
        elif fn == 0x001E:                                    # SAVEDC
            z.sichern((self.pos,))
        else:                                                 # RESTOREDC
            rest = z.wiederherstellen()
            if rest:
                self.pos = rest[0]

    def text(self, fn: int, d: int) -> None:
        """Text eines WMF-Datensatzes (Ansi-Zeichensatz) zeichnen."""
        b = self.b
        if fn == 0x0A32:                                      # EXTTEXTOUT
            y, x, laenge, optionen = self.worte(d, 4)
            t = d + 8 + (8 if optionen & 6 else 0)
            self.z.text(b[t:t + laenge].decode("cp1252", "ignore"), x, y, 0.0 if (self.ausrichtung & 24) == 24 else 1.0)
        else:                                                 # TEXTOUT
            laenge = self.worte(d, 1)[0]
            text = b[d + 2:d + 2 + laenge].decode("cp1252", "ignore")
            y, x = struct.unpack_from("<hh", b, d + 2 + laenge + (laenge & 1))
            self.z.text(text, x, y, 0.0 if (self.ausrichtung & 24) == 24 else 1.0)

    def bitmap(self, d: int) -> None:
        """Eingebettetes Rasterbild eines WMF-Datensatzes zeichnen."""
        b = self.b
        _rop, _usage, _sh, _sb, _ys, _xs, zh, zb, yd, xd = struct.unpack_from("<IHhhhhhhhh", b, d)
        dib = d + 22
        kopf_groesse = struct.unpack_from("<I", b, dib)[0]
        _w, _h, _planes, bpp, komp = struct.unpack_from("<iiHHI", b, dib + 4)
        clr_used = struct.unpack_from("<I", b, dib + 32)[0] if kopf_groesse >= 40 else 0
        palette_bytes = (clr_used or (1 << bpp if bpp <= 8 else 0)) * 4
        zeile = ((abs(_w) * bpp + 31) // 32) * 4
        bild_bytes = zeile * abs(_h) if komp == 0 else struct.unpack_from("<I", b, dib + 20)[0]
        kopf = b[dib:dib + kopf_groesse + palette_bytes]
        bits = b[dib + kopf_groesse + palette_bytes:dib + kopf_groesse + palette_bytes + bild_bytes]
        self.z.bild(b"BM" + struct.pack("<IHHI", 14 + len(kopf) + len(bits), 0, 0, 14 + len(kopf)) + kopf + bits, xd, yd, zb, zh)


def _wmf(b: bytes, off: int, z: _Zeichner) -> None:
    """Alle Datensätze eines WMF ab ``off`` der Reihe nach abspielen."""
    lauf = _WmfLauf(b, z)
    while off + 6 <= len(b):
        groesse, fn = struct.unpack_from("<IH", b, off)
        if groesse < 3 or off + groesse * 2 > len(b):
            break
        ende = off + groesse * 2
        if fn == 0:
            break
        try:
            lauf.satz(fn, off + 6)
        except (struct.error, IndexError, ValueError, OverflowError):
            pass
        off = ende
