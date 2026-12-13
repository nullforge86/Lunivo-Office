"""Unterschrift (Einfügen ▸ Unterschrift): Was auf der Zeichenfläche gezeichnet oder als Name getippt wurde, wird hier zu einem Umriss. Der Kern zeichnet ihn
wie jede freie Form (Bildschirm, PDF, Druck), DOCX speichert ihn als ``a:custGeom``.

Ein Umriss besteht aus Pfadanweisungen in Anteilen 0…1 seiner Größe (``pfad_norm`` einer Form, gezeichnet von ``form_pfad`` in
``core/layout/drucklayout/ausgabe/objekte.py``): ``("M", x, y)``, ``("L", x, y)``, ``("Q", cx, cy, x, y)``, ``("C", x1, y1, x2, y2, x, y)``, ``("Z",)``.

Eine Zeichnung ist eine offene Linie in der Strichfarbe: Die Punkte jedes Strichs werden ausgedünnt (Douglas-Peucker) und als Catmull-Rom-Kurve
geglättet. Ein Schriftzug besteht aus den gefüllten Glyphenumrissen des getippten Namens; die Schrift steckt danach nicht mehr im Dokument, der Schriftzug
sieht also auch dort gleich aus, wo sie fehlt. Beide werden so verkleinert, dass sie höchstens ``BREITE_MAX`` × ``HOEHE_MAX`` groß ins Dokument kommen;
die Strichstärke schrumpft mit, damit das Bild der Zeichenfläche erhalten bleibt."""
from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

from core.formatierung.schrift import PX_JE_PT, standard_engine
from core.textsatz import FontSpec

BREITE_MAX = 240.0                    # Bildpunkte: so breit kommt eine Unterschrift höchstens ins Dokument (gut 6 cm); die Griffe ändern das danach
HOEHE_MAX = 120.0                     # Bildpunkte: höchste Höhe beim Einfügen
GLAETTEN = 0.6                        # Bildpunkte: so weit darf ein ausgelassener Punkt eines Strichs von der verbleibenden Linie abweichen
SCHRIFT_PT = 28.0                     # Größe, in der ein getippter Name gesetzt wird
RAND_SCHRIFT = 1.0                    # Bildpunkte Luft um einen Schriftzug
ARTEN = ("zeichnung", "schriftzug")   # Kennzeichen ``unterschrift`` in den Formdaten

Punkt = tuple[float, float]
Anweisung = tuple


@dataclass(frozen=True)
class Umriss:
    """Ein Umriss: Pfadanweisungen in Anteilen 0…1, Größe im Dokument (Bildpunkte bei 96 dpi), Strichstärke dort (0 bei einem Schriftzug) und ob er
    eine offene Linie (Zeichnung) oder eine gefüllte Fläche (Schriftzug) ist."""
    pfad: tuple[Anweisung, ...]
    breite: float
    hoehe: float
    strich: float
    offen: bool


# ---- Zeichnung -------------------------------------------------------------------------------------------------------------------
def _abstand_zur_strecke(p: Punkt, a: Punkt, b: Punkt) -> float:
    """Abstand des Punktes ``p`` von der Strecke ``a``–``b``."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    laenge2 = dx * dx + dy * dy
    if laenge2 == 0:
        return math.hypot(p[0] - a[0], p[1] - a[1])
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / laenge2))
    return math.hypot(p[0] - (a[0] + t * dx), p[1] - (a[1] + t * dy))


def ausduennen(punkte: Sequence[Punkt], toleranz: float = GLAETTEN) -> list[Punkt]:
    """Douglas-Peucker: nur die Punkte, ohne die die Linie um mehr als ``toleranz`` abwiche (Anfang und Ende bleiben)."""
    if len(punkte) < 3:
        return list(punkte)
    behalten = [False] * len(punkte)
    behalten[0] = behalten[-1] = True
    stapel = [(0, len(punkte) - 1)]
    while stapel:
        a, b = stapel.pop()
        weitester, index = 0.0, -1
        for i in range(a + 1, b):
            d = _abstand_zur_strecke(punkte[i], punkte[a], punkte[b])
            if d > weitester:
                weitester, index = d, i
        if index >= 0 and weitester > toleranz:
            behalten[index] = True
            stapel += [(a, index), (index, b)]
    return [p for p, ja in zip(punkte, behalten) if ja]


def _ohne_doppelte(strich: Sequence[Sequence[float]]) -> list[Punkt]:
    """Die Punkte eines Strichs ohne unmittelbare Wiederholungen."""
    aus: list[Punkt] = []
    for p in strich:
        q = (float(p[0]), float(p[1]))
        if not aus or q != aus[-1]:
            aus.append(q)
    return aus


def _kurve(punkte: Sequence[Punkt], punkt_laenge: float) -> list[Anweisung]:
    """Ein Strich als Pfad: ein einzelner Punkt wird ein kurzes Stück (sichtbar als Punkt), zwei Punkte eine Gerade, mehr eine Catmull-Rom-Kurve."""
    if len(punkte) == 1:
        (x, y), = punkte
        return [("M", x, y), ("L", x + punkt_laenge, y)]
    ops: list[Anweisung] = [("M", *punkte[0])]
    if len(punkte) == 2:
        return ops + [("L", *punkte[1])]
    letzter = len(punkte) - 1
    for i in range(letzter):
        a, b, c = punkte[max(0, i - 1)], punkte[i], punkte[i + 1]
        d = punkte[min(letzter, i + 2)]
        ops.append(("C", b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1]))
    return ops


def koordinaten(ops: Sequence[Anweisung]) -> list[Punkt]:
    """Alle Punkte der Anweisungen (Kurven mit ihren Steuerpunkten, deren Hülle die Kurve enthält)."""
    return [(float(o[i]), float(o[i + 1])) for o in ops for i in range(1, len(o) - 1, 2)]


def _normiert(ops: Sequence[Anweisung], rand: float, strich: float, offen: bool) -> Umriss | None:
    """Die Anweisungen (Bildpunkte) als Umriss in Anteilen 0…1 seines Rechtecks mit ``rand`` ringsum, verkleinert auf höchstens
    ``BREITE_MAX`` × ``HOEHE_MAX``; ``None`` ohne Punkte."""
    pts = koordinaten(ops)
    if not pts:
        return None
    x0, y0 = min(x for x, _y in pts) - rand, min(y for _x, y in pts) - rand
    b, h = max(x for x, _y in pts) + rand - x0, max(y for _x, y in pts) + rand - y0
    if b <= 0 or h <= 0:
        return None

    def norm(o: Anweisung) -> Anweisung:
        """Eine Anweisung in Anteilen des Rechtecks."""
        return (o[0],) + tuple((v - x0) / b if i % 2 == 0 else (v - y0) / h for i, v in enumerate(o[1:]))
    faktor = _faktor(b, h)
    return Umriss(tuple(norm(o) for o in ops), b * faktor, h * faktor, strich * faktor, offen)


def _faktor(breite: float, hoehe: float) -> float:
    """Verkleinerung auf höchstens ``BREITE_MAX`` × ``HOEHE_MAX`` (nie vergrößern)."""
    return min(1.0, BREITE_MAX / max(breite, 1.0), HOEHE_MAX / max(hoehe, 1.0))


def einpassen(breite: float, hoehe: float) -> tuple[float, float]:
    """Größe einer Unterschrift als Bild im Dokument: höchstens ``BREITE_MAX`` × ``HOEHE_MAX``, das Seitenverhältnis bleibt."""
    faktor = _faktor(float(breite), float(hoehe))
    return float(breite) * faktor, float(hoehe) * faktor


def zeichnung(striche: Sequence[Sequence[Sequence[float]]], staerke_pt: float) -> Umriss | None:
    """Die Striche der Zeichenfläche (je Strich die Punkte in Bildpunkten) mit der Strichstärke ``staerke_pt`` als geglättete offene Linie;
    ``None``, wenn nichts gezeichnet ist."""
    strich = max(0.0, float(staerke_pt)) * PX_JE_PT
    ops: list[Anweisung] = []
    for s in striche:
        punkte = ausduennen(_ohne_doppelte(s))
        if punkte:
            ops += _kurve(punkte, strich / 2)
    return _normiert(ops, strich / 2 + RAND_SCHRIFT, strich, True)


# ---- Schriftzug ------------------------------------------------------------------------------------------------------------------
def schriftzug(text: str, familie: str, groesse_pt: float = SCHRIFT_PT) -> Umriss | None:
    """Der getippte Name in der Schrift ``familie`` als gefüllte Glyphenumrisse; ``None`` ohne sichtbare Zeichen."""
    text = " ".join(str(text).split())
    if not text:
        return None
    ops = standard_engine().glyphen_pfad(text, FontSpec(str(familie), float(groesse_pt)), 0.0, 0.0)
    return _normiert(ops, RAND_SCHRIFT, 0.0, False)


# ---- Formdaten -------------------------------------------------------------------------------------------------------------------
def form_daten(u: Umriss, farbe: str) -> dict:
    """Die Daten der freien Form, die den Umriss zeigt: eine Zeichnung als Linie in ``farbe``, ein Schriftzug gefüllt in ``farbe``.
    ``unterschrift`` kennzeichnet die Art (``ARTEN``)."""
    pfad = [list(o) for o in u.pfad]
    if u.offen:
        return {"form": "freiform", "pfad_norm": pfad, "offen": True, "fuell": "", "linie": farbe, "strich": u.strich, "text": "",
                "unterschrift": ARTEN[0]}
    return {"form": "freiform", "pfad_norm": pfad, "fuell": farbe, "linie": "", "strich": 0.0, "text": "", "unterschrift": ARTEN[1]}
