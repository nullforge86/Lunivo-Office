"""Gedrehter Fließtext (Seitenlayout ▸ Textrichtung): Der Seitenlauf setzt den Text eines gedrehten Abschnitts waagerecht auf dem gedrehten Blatt
(``PageSettings.satzseite``); ``aufs_blatt`` legt die Plätze danach aufs echte Blatt. Jeder Platz bleibt eine waagerecht gesetzte Zeile (Zelle,
Note …) und merkt sich, um wie viel Grad sie gedreht gezeichnet wird (``Platz.drehung``). Die übrigen Hilfen rechnen zwischen dem Blatt und den
eigenen Koordinaten eines gedrehten Platzes um — x entlang der Zeile, y quer dazu — für Zeichnen, Treffer, Schreibmarke und Auswahl."""
from __future__ import annotations

from contextlib import contextmanager

from core.geometrie import Point, Rect, mm_to_px


def _aufs_blatt(r: Rect, einr) -> Rect:
    """Ein Rechteck des gedrehten Blattes auf dem echten Blatt der Einrichtung ``einr``."""
    breite, hoehe = mm_to_px(einr.width_mm), mm_to_px(einr.height_mm)
    if einr.drehung == 270:
        return Rect(r.y, hoehe - r.x - r.width, r.height, r.width)
    neu = Rect(breite - r.y - r.height, r.x, r.height, r.width)
    if einr.textrichtung == "senkrecht_lr":                   # Zeilen von links nach rechts: an der Mitte der Textfläche gespiegelt, jede bleibt gedreht
        links, rechts = mm_to_px(einr.margin_left_mm), breite - mm_to_px(einr.margin_right_mm)
        neu = Rect(links + rechts - neu.right, neu.y, neu.width, neu.height)
    return neu


def aufs_blatt(erg) -> None:
    """Die Plätze aller Blätter mit gedrehtem Fließtext vom gedrehten aufs echte Blatt legen, samt den Zeilen der Absätze und den freien Objekten.
    Läuft nach dem Seitenlauf und vor den Kopf- und Fußzeilen, die waagerecht bleiben."""
    gedreht = {s.index: s.einrichtung for s in erg.seiten if s.drehung}
    if not gedreht:
        return
    for index, einr in gedreht.items():
        for p in erg.seiten[index].plaetze:
            p.rect, p.drehung = _aufs_blatt(p.rect, einr), einr.drehung
    for ort in erg.absaetze.values():
        ort.zeilen = [(s, z, _aufs_blatt(r, gedreht[s]) if s in gedreht else r) for s, z, r in ort.zeilen]
    erg.objekte = {k: (s, _aufs_blatt(r, gedreht[s]) if s in gedreht else r) for k, (s, r) in erg.objekte.items()}


def dicke(r: Rect, grad: int) -> float:
    """Ausdehnung des Platzes ``r`` quer zu seiner Zeile."""
    return r.width if grad else r.height


def ins_lokale(r: Rect, grad: int, punkt: Point) -> Point:
    """Punkt des Blattes → eigene Koordinaten des Platzes ``r``, der um ``grad`` gedreht steht."""
    if grad == 270:
        return Point(r.bottom - punkt.y, punkt.x - r.x)
    if grad:
        return Point(punkt.y - r.y, r.right - punkt.x)
    return Point(punkt.x - r.x, punkt.y - r.y)


def aus_lokalem(r: Rect, grad: int, lokal: Rect) -> Rect:
    """Rechteck in eigenen Koordinaten des Platzes ``r``, der um ``grad`` gedreht steht → Rechteck auf dem Blatt."""
    if grad == 270:
        return Rect(r.x + lokal.y, r.bottom - lokal.x - lokal.width, lokal.height, lokal.width)
    if grad:
        return Rect(r.right - lokal.y - lokal.height, r.y + lokal.x, lokal.height, lokal.width)
    return Rect(r.x + lokal.x, r.y + lokal.y, lokal.width, lokal.height)


@contextmanager
def gedreht_zeichnen(b, r: Rect, grad: int):
    """Einen Platz zeichnen: ohne Drehung in ``r`` selbst, sonst in seinem eigenen (waagerechten) Rechteck auf dem gedrehten Zeichenziel ``b``."""
    if not grad:
        yield r
        return
    ursprung = Point(r.x, r.bottom) if grad == 270 else Point(r.right, r.y)
    b.push_state(translate=ursprung, rotate=float(grad))
    try:
        yield Rect(0.0, 0.0, r.height, r.width)
    finally:
        b.pop_state()
