"""Anpassungsgriffe der Formen (die gelbe Raute): wo der Griff einer Form liegt und welcher Wert aus seiner gezogenen Lage folgt.

Die Parameter einer Form stehen als Liste ``adj`` (Zahlen, Anteile von Breite/Höhe) in ``daten["adj"]``; ihre Standardwerte, Grenzen und den Umriss
liefert der Kern (``core/geometrie/formenkatalog.py``). Jede anpassbare Form hat hier einen Eintrag in ``ANPASS``: ``griffe(r, adj)`` (eine Lage je
Parameter) und ``wert(r, i, punkt)`` (Parameter ``i`` aus der Lage des gezogenen Griffs). Keine Geometrie der Form selbst."""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF

from writer.anbindung import formenkatalog_anpassung


def _pt(r: QRectF, x: float, y: float) -> QPointF:
    """Punkt aus Anteilen des Rechtecks."""
    return QPointF(r.left() + x * r.width(), r.top() + y * r.height())


def _anteil(r: QRectF, p: QPointF) -> tuple[float, float]:
    """Punkt als Anteile des Rechtecks."""
    return (p.x() - r.left()) / max(1e-9, r.width()), (p.y() - r.top()) / max(1e-9, r.height())


# ---- Rundrechtecke: [Radius] als Anteil der kürzeren Seite ------------------------------------------------------------------------
_RUND = {"griffe": lambda r, a: [QPointF(r.left() + min(r.width(), r.height()) * a[0], r.top())],
         "wert": lambda r, i, p: (p.x() - r.left()) / max(1e-9, min(r.width(), r.height()))}

# ---- Sterne: [Spitzentiefe] = Innenradius als Anteil des Außenradius ---------------------------------------------------------------
_STERN = {"griffe": lambda r, a: [_pt(r, 0.5, 0.5 - 0.5 * a[0])], "wert": lambda r, i, p: (0.5 - _anteil(r, p)[1]) / 0.5}

# ---- Blockpfeile: Längsachse u (0 → 1 in Pfeilrichtung), Querachse v ---------------------------------------------------------------
_RICHTUNG = {"rechts": lambda u, v: (u, v), "links": lambda u, v: (1 - u, v), "unten": lambda u, v: (v, u), "oben": lambda u, v: (v, 1 - u)}
_RUECK = {"rechts": lambda x, y: (x, y), "links": lambda x, y: (1 - x, y), "unten": lambda x, y: (y, x), "oben": lambda x, y: (1 - y, x)}


def _pfeil(richtung: str) -> dict:
    """[Schaft (Dicke als Anteil der Quermaße), Kopf (Länge des Kopfes als Anteil der Längsmaße)]."""
    f, rf = _RICHTUNG[richtung], _RUECK[richtung]

    def wert(r, i, p):
        """Neuer Anpasswert aus der Griffposition."""
        u, v = rf(*_anteil(r, p))
        return (1 - 2 * v) if i == 0 else 1 - u
    return {"griffe": lambda r, a: [_pt(r, *f(0.5 * (1 - a[1]), 0.5 - a[0] / 2)), _pt(r, *f(1 - a[1], 0))], "wert": wert}


def _doppelpfeil(waagrecht: bool) -> dict:
    """[Schaft, Kopf (je Seite, Anteil der Längsmaße)]."""
    def f(u, v):
        """Koordinaten je nach Ausrichtung tauschen."""
        return (u, v) if waagrecht else (v, u)

    def wert(r, i, p):
        """Neuer Anpasswert aus der Griffposition."""
        u, v = f(*_anteil(r, p))
        return (1 - 2 * v) if i == 0 else u
    return {"griffe": lambda r, a: [_pt(r, *f(0.5, 0.5 - a[0] / 2)), _pt(r, *f(a[1], 0))], "wert": wert}


_LINKS_OBEN = {"griffe": lambda r, a: [_pt(r, a[0], 0)], "wert": lambda r, i, p: _anteil(r, p)[0]}      # Trapez, Parallelogramm, Dreieck

ANPASS: dict[str, dict] = {
    "Abgerundetes Rechteck": _RUND, "Alternativer Prozess": _RUND, "Grenzstelle": _RUND,
    **{f"Stern mit {n} Zacken": _STERN for n in (4, 5, 6, 8, 10, 12, 16, 24, 32)},
    "Pfeil nach rechts": _pfeil("rechts"), "Pfeil nach links": _pfeil("links"), "Pfeil nach oben": _pfeil("oben"), "Pfeil nach unten": _pfeil("unten"),
    "Pfeil links und rechts": _doppelpfeil(True), "Pfeil oben und unten": _doppelpfeil(False),
    "Fünfeck-Pfeil": {"griffe": lambda r, a: [_pt(r, 1 - a[0], 0)], "wert": lambda r, i, p: 1 - _anteil(r, p)[0]},
    "Kreuz": {"griffe": lambda r, a: [_pt(r, 0.5 - a[0] / 2, 0)], "wert": lambda r, i, p: 1 - 2 * _anteil(r, p)[0]},
    "Trapez": _LINKS_OBEN, "Parallelogramm": _LINKS_OBEN, "Dreieck": _LINKS_OBEN,
    "Ring": {"griffe": lambda r, a: [QPointF(r.center().x(), r.top() + min(r.width(), r.height()) * a[0])],
             "wert": lambda r, i, p: (p.y() - r.top()) / max(1e-9, min(r.width(), r.height()))},
}


def anpassbar(name: str) -> bool:
    """Wahr, wenn die Form Anpassgriffe hat."""
    return name in ANPASS


def standard(name: str) -> list[float]:
    """Standard-Anpasswerte der Form."""
    return list(formenkatalog_anpassung(name)[0]) if name in ANPASS else []


def _voll(name: str, adj) -> list[float]:
    """Die Parameter mit Standardwerten für fehlende Stellen, auf die Grenzen begrenzt."""
    werte, grenzen = formenkatalog_anpassung(name)
    adj = list(adj or [])
    return [min(max(float(adj[i]) if i < len(adj) else werte[i], lo), hi) for i, (lo, hi) in enumerate(grenzen)]


def griffe(name: str, r: QRectF, adj=None) -> list[QPointF]:
    """Die Lage der Anpassungsgriffe (je Parameter einer) im selben Koordinatensystem wie ``r``."""
    return ANPASS[name]["griffe"](r, _voll(name, adj)) if name in ANPASS else []


def setzen(name: str, wert: float, adj=None, index: int = 0) -> list[float]:
    """Neue Parameterliste: Parameter ``index`` = ``wert`` (auf die Grenzen begrenzt), die anderen bleiben."""
    if name not in ANPASS:
        return []
    a = _voll(name, adj)
    if 0 <= index < len(a):
        lo, hi = formenkatalog_anpassung(name)[1][index]
        a[index] = min(max(float(wert), lo), hi)
    return a


def wert_aus_punkt(name: str, r: QRectF, punkt: QPointF, index: int = 0) -> float:
    """Der Parameter ``index``, wenn der Griff an ``punkt`` gezogen wird (auf die Grenzen begrenzt)."""
    grenzen = formenkatalog_anpassung(name)[1] if name in ANPASS else ()
    if not 0 <= index < len(grenzen):
        return 0.0
    lo, hi = grenzen[index]
    return min(max(ANPASS[name]["wert"](r, index, punkt), lo), hi)
