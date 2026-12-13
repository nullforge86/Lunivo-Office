"""Mehrere Rechtecke zueinander anordnen (Ausrichten-Menü): an einem Bezugsrahmen ausrichten, zwischen seinen Kanten gleichmäßig verteilen oder auf
seine Höhe, Breite oder Größe bringen."""
from __future__ import annotations

from collections.abc import Sequence

from core.geometrie.rect import Rect

AUSRICHTEN = ("links", "mitte", "rechts", "oben", "mittig", "unten")
VERTEILEN = ("h_verteilen", "v_verteilen")
ANGLEICHEN = ("gleiche_hoehe", "gleiche_breite", "gleiche_groesse")
ANORDNUNGEN = AUSRICHTEN + VERTEILEN + ANGLEICHEN
WAAGERECHT = ("links", "mitte", "rechts", "h_verteilen")


def umfang(rechtecke: Sequence[Rect]) -> Rect:
    """Das kleinste Rechteck um alle Rechtecke."""
    links, oben = min(r.x for r in rechtecke), min(r.y for r in rechtecke)
    rechts, unten = max(r.x + r.width for r in rechtecke), max(r.y + r.height for r in rechtecke)
    return Rect(links, oben, rechts - links, unten - oben)


def anordnen(rechtecke: Sequence[Rect], wie: str, bezug: Rect) -> list[Rect]:
    """Die neuen Rechtecke in derselben Reihenfolge. ``wie``: eine der ``ANORDNUNGEN``; ``bezug``: der Rahmen, an dem ausgerichtet, zwischen dessen
    Kanten verteilt bzw. an dessen Höhe und Breite angeglichen wird."""
    if wie in AUSRICHTEN:
        return [_ausrichten(r, wie, bezug) for r in rechtecke]
    if wie in VERTEILEN:
        return _verteilen(rechtecke, wie in WAAGERECHT, bezug)
    if wie in ANGLEICHEN:
        return [Rect(r.x, r.y, r.width if wie == "gleiche_hoehe" else bezug.width, r.height if wie == "gleiche_breite" else bezug.height)
                for r in rechtecke]
    raise ValueError(wie)


def _ausrichten(r: Rect, wie: str, b: Rect) -> Rect:
    """Ein Rechteck an einer Kante oder der Mitte des Bezugs ausrichten; die andere Richtung bleibt."""
    if wie == "links":
        return Rect(b.x, r.y, r.width, r.height)
    if wie == "mitte":
        return Rect(b.x + (b.width - r.width) / 2, r.y, r.width, r.height)
    if wie == "rechts":
        return Rect(b.x + b.width - r.width, r.y, r.width, r.height)
    if wie == "oben":
        return Rect(r.x, b.y, r.width, r.height)
    if wie == "mittig":
        return Rect(r.x, b.y + (b.height - r.height) / 2, r.width, r.height)
    return Rect(r.x, b.y + b.height - r.height, r.width, r.height)


def _verteilen(rechtecke: Sequence[Rect], waagerecht: bool, b: Rect) -> list[Rect]:
    """Gleiche Abstände zwischen den Rechtecken (in ihrer bisherigen Reihenfolge von links bzw. oben); die äußeren liegen an den Kanten des Bezugs,
    ein einzelnes in seiner Mitte."""
    def lage(r: Rect) -> float:
        """Linke bzw. obere Kante."""
        return r.x if waagerecht else r.y

    def mass(r: Rect) -> float:
        """Breite bzw. Höhe."""
        return r.width if waagerecht else r.height
    start, platz = (b.x, b.width) if waagerecht else (b.y, b.height)
    frei = platz - sum(mass(r) for r in rechtecke)
    luecke = frei / (len(rechtecke) - 1) if len(rechtecke) > 1 else frei / 2
    pos = start if len(rechtecke) > 1 else start + luecke
    neu = list(rechtecke)
    for i in sorted(range(len(rechtecke)), key=lambda i: lage(rechtecke[i])):
        r = rechtecke[i]
        neu[i] = Rect(pos, r.y, r.width, r.height) if waagerecht else Rect(r.x, pos, r.width, r.height)
        pos += mass(r) + luecke
    return neu
