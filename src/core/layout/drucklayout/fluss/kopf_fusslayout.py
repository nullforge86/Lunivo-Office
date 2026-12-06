"""Kopf- und Fußzeilen der Seiten, ohne Qt: aus der Seiteneinrichtung des Abschnitts den gesetzten Text je Seite, mit Seitenzahl in der gewählten
Zahlenart (auch mit Kapitelnummer), Seitenzahl-Gesamt und der Wahl zwischen erster, gerader und gewöhnlicher Zeile.

Ergebnis sind ``Platz``-Einträge der Art ``kopfzeile`` und ``fusszeile`` auf jeder Seite; ``block_id`` ist der Index des Abschnitts, ``daten`` der
gesetzte ``Absatzsatz`` (sein Text enthält die ersetzten Platzhalter).
"""
from __future__ import annotations

from core.dokument import Dokument, absaetze_in
from core.dokument.kopf_fusszeilen import TABSTOPP_ABSTAND, tabstopp_aufloesen
from core.layout.drucklayout.objektlage import freies_objekt_rechteck as objekt_rechteck
from core.formatvorlagen import ueberschriftsebene
from core.listen import nummer_text
from core.geometrie import Rect, mm_to_px
from core.textsatz import TextLayoutEngine
from core.textsatz import absatz_setzen
import core.layout.drucklayout.grundlagen as F
from core.layout.drucklayout.grundlagen import Ergebnis, Platz

AUSRICHTUNG = {"left": "left", "center": "center", "right": "right"}
LINIE_ABSTAND_PX = 1.0                          # zwischen Text der Kopfzeile und ihrer Linie
LINIE_PLATZ_PX = 14.0                           # Platz der Linie; die höchste Art (Mehrfachlinie mit weitem Abstand) füllt ihn


def _ausrichtung(align: str, nummer: int) -> str:
    """links/mitte/rechts, oder aussen/innen: auf ungeraden Seiten steht „außen“ rechts, auf geraden links."""
    if align in ("aussen", "innen"):
        rechts = (align == "aussen") == (nummer % 2 == 1)
        return "right" if rechts else "left"
    return AUSRICHTUNG.get(align, "center")


def _kapitelnummern(dok: Dokument, erg: Ergebnis, ebene: int) -> dict:
    """Seitenindex → Nummer der letzten Überschrift der Ebene ``ebene``, die auf oder vor der Seite steht (0: noch keine)."""
    seite_von_absatz = {a.id: erg.seite_von(a.id) for a in dok.absaetze() if a.id in erg.absaetze}
    stand, je_seite, letzter_index = 0, {}, -1
    for a in dok.absaetze():
        s = seite_von_absatz.get(a.id)
        if s is None:
            continue
        for i in range(letzter_index + 1, s):
            je_seite.setdefault(i, stand)
        letzter_index = max(letzter_index, s - 1)
        if ueberschriftsebene(dok, a) == ebene:
            stand += 1
        je_seite[s] = stand
    for i in range(len(erg.seiten)):
        je_seite.setdefault(i, stand)
    return je_seite


def kopf_fuss_objekte_setzen(dok: Dokument, erg: Ergebnis) -> None:
    """Frei positionierte Objekte der Kopf- und Fußzeile (``FreiesObjekt.wiederholen``) auf jedes Blatt des Abschnitts ihres Ankers legen.
    Auf dem ersten Blatt des Abschnitts liegt das Objekt selbst (Auswahl, Verschieben), auf den übrigen eine Kopie, die nur gezeichnet wird."""
    objekte = [o for o in dok.objekte.values() if o.wiederholen and not o.versteckt]
    if not objekte:
        return
    abschnitt_von = {a.id: nr for nr, abschnitt in enumerate(dok.abschnitte) for a in absaetze_in(abschnitt.bloecke)}
    erste: set = set()
    for seite in erg.seiten:
        p = seite.einrichtung
        if p is None:
            continue
        ml, mt = mm_to_px(p.margin_left_mm), mm_to_px(p.margin_top_mm)
        for o in sorted(objekte, key=lambda x: x.ebene):
            if abschnitt_von.get(o.anker) != seite.abschnitt:
                continue
            r = objekt_rechteck(o, mm_to_px(p.width_mm), mm_to_px(p.height_mm), ml, mt, p.content_width_px, p.content_height_px, seite=seite.nummer)
            seite.plaetze.append(Platz("objekt", r, o.id, daten=o.umbruch, kopie=o.id in erste))
            if o.id not in erste:
                erste.add(o.id)
                erg.objekte[o.id] = (seite.index, r)


def kopf_fuss_setzen(engine: TextLayoutEngine, dok: Dokument, erg: Ergebnis) -> None:
    """Setzt Kopf- und Fußzeile jeder Seite und trägt sie als Plätze ein."""
    kopf_fuss_objekte_setzen(dok, erg)
    gesamt = len(erg.seiten)
    erste_im_abschnitt: dict = {}
    for s in erg.seiten:
        erste_im_abschnitt.setdefault(s.abschnitt, s.index)
    kapitel: dict = {}
    for seite in erg.seiten:
        p = seite.einrichtung
        if p is None:
            continue
        blatt = seite.index - erste_im_abschnitt[seite.abschnitt] + 1
        kopf, fuss = p.kopf_fuss(blatt, seite.nummer)
        if p.kapitel_ebene and p.kapitel_ebene not in kapitel:
            kapitel[p.kapitel_ebene] = _kapitelnummern(dok, erg, p.kapitel_ebene)
        zahl = nummer_text(p.seiten_format, seite.nummer)
        if p.kapitel_ebene:
            k = kapitel[p.kapitel_ebene].get(seite.index, 0)
            if k:
                zahl = f"{nummer_text(p.seiten_format, k)}{p.kapitel_trenner}{zahl}"
        breite = p.content_width_px
        links = mm_to_px(p.margin_left_mm)
        for art, zeile in (("kopfzeile", kopf), ("fusszeile", fuss)):
            mit_linie = art == "kopfzeile" and bool(zeile.linie)
            if zeile.is_empty() and not mit_linie:
                continue
            text =zeile.text.replace("{PAGE}", zahl).replace("{PAGES}", str(gesamt))
            z = {"schrift": zeile.fmt.get("family"), "groesse_pt": zeile.fmt.get("size_pt"), "fett": zeile.fmt.get("bold"),
                 "kursiv": zeile.fmt.get("italic"), "unterstrichen": zeile.fmt.get("underline"), "farbe": zeile.fmt.get("color")}
            z = {k: v for k, v in z.items() if v is not None}
            z = {**{k: v for k, v in dok.standardformat.items() if k in ("schrift", "groesse_pt")}, **z}
            grund = dok.standardformat.get("kopffuss") or {}                            # Zeilenabstand und Abstand nach dem Absatz der Grundvorlage
            z_art, z_wert = F.zeilenabstand(grund)
            ausrichtung, stopps, tab_abstand, fuellung = _ausrichtung(zeile.align, seite.nummer), (), 0.0, {}
            mit_stopps = tabstopp_aufloesen(text, breite)
            if mit_stopps is not None:                                  # Ausrichtungstabstopps messen vom linken Rand der Zeile
                text, stopps, fuellung = mit_stopps
                ausrichtung, tab_abstand = "left", TABSTOPP_ABSTAND
            satz = absatz_setzen(engine, [(text, F.schrift(z), F.stil(z))], breite, ausrichtung, zeilen_art=z_art, zeilen_wert=z_wert,
                                 tabs=stopps, tab_abstand=tab_abstand, tab_fuell=fuellung)
            if art == "kopfzeile":
                y = mm_to_px(p.kopf_abstand_mm)
            else:
                y = mm_to_px(p.height_mm) - mm_to_px(p.fuss_abstand_mm) - F.abstaende(grund)[1] - satz.hoehe
            seite.plaetze.append(Platz(art, Rect(links, y, breite, satz.hoehe), seite.abschnitt, daten=satz))
            if mit_linie:
                seite.plaetze.append(Platz("kopflinie", Rect(links, y + satz.hoehe + LINIE_ABSTAND_PX, breite, LINIE_PLATZ_PX), seite.abschnitt,
                                           daten=(zeile.linie, zeile.linie_farbe)))
