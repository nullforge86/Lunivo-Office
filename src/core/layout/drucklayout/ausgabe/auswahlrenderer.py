"""Auswahl, Schreibmarke und Formatierungszeichen auf dem Blatt zeichnen. Alle Maße kommen aus dem Layout (``core.layout.drucklayout.marke.schreibmarke``)."""
from __future__ import annotations

from core.geometrie import Point, Rect
from core.layout.drucklayout.fluss import umbruch_art
from core.layout.drucklayout.grundlagen import Ergebnis, gedreht_zeichnen
from core.textsatz import FontSpec
from core.layout.drucklayout.ausgabe.backend import RenderTarget, Style

def zeichne_auswahl(b: RenderTarget, rechtecke: list[Rect], farbe: tuple[int, int, int, int]) -> None:
    """Die Flächen einer Auswahl auf der Seite (``core.layout.drucklayout.marke.schreibmarke.auswahl_rechtecke``) in der Auswahlfarbe."""
    for r in rechtecke:
        b.draw_rect(r, Style(color=farbe, width=0, filled=True))


def zeichne_cursor(b: RenderTarget, rect: Rect, farbe: tuple[int, int, int, int]) -> None:
    """Die Schreibmarke (``core.layout.drucklayout.marke.schreibmarke.cursor_rechteck``)."""
    b.draw_rect(rect, Style(color=farbe, width=0, filled=True))


FORMATZEICHEN_FARBE = (130, 140, 160, 255)


def zeichne_formatzeichen(b: RenderTarget, erg: Ergebnis, index: int, absatzmarken: bool, leerzeichen: bool) -> None:
    """Formatierungszeichen auf der Seite: ¶ am Ende jedes Absatzes, ↵ am Zeilenwechsel, · für Leerzeichen und → für Tabulatoren (in gedrehtem
    Fließtext mit der Zeile gedreht)."""
    for p in erg.seiten[index].plaetze:
        if p.art != "zeile" or p.kopie:
            continue
        satz = erg.absaetze[p.block_id].satz
        erste = next((lauf for lauf in satz.laeufe if isinstance(lauf.schrift, FontSpec)), None)
        if erste is None:
            continue
        with gedreht_zeichnen(b, p.rect, p.drehung) as r:
            _formatzeichen_zeile(b, satz, p.zeile, r, erste.schrift, absatzmarken, leerzeichen)


def _formatzeichen_zeile(b: RenderTarget, satz, zeile: int, rect: Rect, schrift, absatzmarken: bool, leerzeichen: bool) -> None:
    """Die Formatierungszeichen einer Zeile in ihr Rechteck ``rect``."""
    z = satz.zeilen[zeile]
    grundlinie = rect.y + z.box.ascent
    stil = Style(color=FORMATZEICHEN_FARBE)
    if leerzeichen:
        for i in range(z.box.start, z.ende):
            zeichen = satz.text[i]
            if zeichen == " " or zeichen == "\t":
                x1, x2 = satz.segment(i, i + 1, zeile)
                b.draw_text("→" if zeichen == "\t" else "·", Point(rect.x + x1 + (0.0 if zeichen == "\t" else max(0.0, (x2 - x1) / 2 - 1.5)), grundlinie),
                            schrift, stil)
    umbruch = umbruch_art(satz, z)                                       # Seiten-/Spaltenumbruch mitten im Absatz: mit Namen statt ↵
    marke = {"seite": "·· Seitenumbruch ··", "spalte": "·· Spaltenumbruch ··"}.get(umbruch or "")
    if absatzmarken and zeile == len(satz.zeilen) - 1:
        letzte_x = satz.cursor_x(z.ende - 1 if z.ende > z.box.start and satz.text[z.ende - 1] in "\n\u2028" else z.ende, zeile)
        if marke:
            b.draw_text(marke, Point(rect.x + letzte_x + 1, grundlinie), schrift, stil)
            letzte_x += 150.0
        b.draw_text("¶", Point(rect.x + letzte_x + 1, grundlinie), schrift, stil)
    elif absatzmarken and satz.text[z.box.start:z.ende].endswith("\u2028"):
        b.draw_text(marke or "↵", Point(rect.x + satz.cursor_x(z.ende - 1, zeile), grundlinie), schrift, stil)
