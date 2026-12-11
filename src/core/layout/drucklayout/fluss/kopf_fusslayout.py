"""Kopf- und Fußzeilen der Seiten: aus der Seiteneinrichtung des Abschnitts den gesetzten Text je Seite, mit Seitenzahl in der gewählten
Zahlenart (auch mit Kapitelnummer), Seitenzahl-Gesamt und der Wahl zwischen erster, gerader und gewöhnlicher Zeile.

Ergebnis sind ``Platz``-Einträge der Art ``kopfzeile`` und ``fusszeile`` auf jeder Seite; ``block_id`` ist der Index des Abschnitts, ``daten`` der
gesetzte ``Absatzsatz`` (sein Text enthält die ersetzten Platzhalter).
"""
from __future__ import annotations

from core.dokument import Dokument, absaetze_in
from core.dokument.kopf_fusszeilen import TABSTOPP_ABSTAND, bearbeitungstext, feld_anzeige, tabstopp_aufloesen
from core.layout.drucklayout.objektlage import freies_objekt_rechteck as objekt_rechteck
from core.formatvorlagen import ueberschriftsebene
from core.listen import nummer_text
from core.geometrie import Rect, mm_to_px
from core.textsatz import TextLayoutEngine
from core.textsatz import absatz_setzen
import core.layout.drucklayout.grundlagen as F
from core.layout.drucklayout.grundlagen import Ergebnis, Platz
from core.layout.drucklayout.marke import CURSOR_BREITE

AUSRICHTUNG = {"left": "left", "center": "center", "right": "right"}
LINIE_ABSTAND_PX = 1.0                          # zwischen Text der Kopfzeile und ihrer Linie
LINIE_PLATZ_PX = 14.0                           # Platz der Linie; die höchste Art (Mehrfachlinie mit weitem Abstand) füllt ihn
FELD_GRUND = (0, 0, 0, 40)                      # grauer Grund der Felder (Seitenzahl) beim Schreiben in der Zeile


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


def _seitenzahl(dok: Dokument, erg: Ergebnis, seite, kapitel: dict) -> str:
    """Die Seitenzahl, die das Blatt zeigt: in der Zahlenart des Abschnitts, auf Wunsch mit Kapitelnummer (``kapitel`` merkt die Nummern je Ebene)."""
    p = seite.einrichtung
    zahl = nummer_text(p.seiten_format, seite.nummer)
    if p.kapitel_ebene:
        if p.kapitel_ebene not in kapitel:
            kapitel[p.kapitel_ebene] = _kapitelnummern(dok, erg, p.kapitel_ebene)
        k = kapitel[p.kapitel_ebene].get(seite.index, 0)
        if k:
            zahl = f"{nummer_text(p.seiten_format, k)}{p.kapitel_trenner}{zahl}"
    return zahl


def _zeile_setzen(engine: TextLayoutEngine, dok: Dokument, p, zeile, art: str, nummer: int, text: str):
    """Die Zeile ``zeile`` (Text mit eingesetzten Seitenzahlen) setzen: → (``Absatzsatz``, Rechteck auf dem Blatt)."""
    breite = p.content_width_px
    z = {"schrift": zeile.fmt.get("family"), "groesse_pt": zeile.fmt.get("size_pt"), "fett": zeile.fmt.get("bold"),
         "kursiv": zeile.fmt.get("italic"), "unterstrichen": zeile.fmt.get("underline"), "farbe": zeile.fmt.get("color")}
    z = {k: v for k, v in z.items() if v is not None}
    z = {**{k: v for k, v in dok.standardformat.items() if k in ("schrift", "groesse_pt")}, **z}
    grund = dok.standardformat.get("kopffuss") or {}                            # Zeilenabstand und Abstand nach dem Absatz der Grundvorlage
    z_art, z_wert = F.zeilenabstand(grund)
    ausrichtung, stopps, tab_abstand, fuellung = _ausrichtung(zeile.align, nummer), (), 0.0, {}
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
    return satz, Rect(mm_to_px(p.margin_left_mm), y, breite, satz.hoehe)


def _zeilen_der_seite(seite, erste: int) -> tuple:
    """(Kopfzeile, Fußzeile), die das Blatt nach der Einrichtung seines Abschnitts trägt; ``erste``: Index des ersten Blattes im Abschnitt."""
    return seite.einrichtung.kopf_fuss(seite.index - erste + 1, seite.nummer)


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
        kopf, fuss = _zeilen_der_seite(seite, erste_im_abschnitt[seite.abschnitt])
        zahl = _seitenzahl(dok, erg, seite, kapitel)
        for art, zeile in (("kopfzeile", kopf), ("fusszeile", fuss)):
            mit_linie = art == "kopfzeile" and bool(zeile.linie)
            if zeile.is_empty() and not mit_linie:
                continue
            satz, r = _zeile_setzen(engine, dok, p, zeile, art, seite.nummer, zeile.text.replace("{PAGE}", zahl).replace("{PAGES}", str(gesamt)))
            seite.plaetze.append(Platz(art, r, seite.abschnitt, daten=satz))
            if mit_linie:
                seite.plaetze.append(Platz("kopflinie", Rect(r.x, r.y + satz.hoehe + LINIE_ABSTAND_PX, r.width, LINIE_PLATZ_PX), seite.abschnitt,
                                           daten=(zeile.linie, zeile.linie_farbe)))


class KopfFussLage:
    """Die Kopf- oder Fußzeile (``art`` „kopfzeile“/„fusszeile“) auf dem Blatt ``seite`` beim Schreiben: Stellen zählen im Bearbeitungstext (jedes
    Feld ein Zeichen, ``bearbeitungstext``), Punkte und Rechtecke in Seitenkoordinaten. Gesetzt wird wie auf dem Blatt, auch eine leere Zeile."""

    def __init__(self, engine: TextLayoutEngine, dok: Dokument, erg: Ergebnis, seite: int, art: str):
        """Die Zeile des Blattes setzen und die Stellen des Bearbeitungstextes auf den gezeigten Text abbilden."""
        s = erg.seiten[seite]
        kopf, fuss = _zeilen_der_seite(s, next(x.index for x in erg.seiten if x.abschnitt == s.abschnitt))
        zeile = kopf if art == "kopfzeile" else fuss
        zahl, gesamt = _seitenzahl(dok, erg, s, {}), str(len(erg.seiten))
        self.text = bearbeitungstext(zeile.text)
        self.teile = feld_anzeige(self.text, zahl, gesamt)
        self.satz, self.rect = _zeile_setzen(engine, dok, s.einrichtung, zeile, art, s.nummer, zeile.text.replace("{PAGE}", zahl).replace("{PAGES}", gesamt))
        p = s.einrichtung
        if art == "kopfzeile":                                  # der Bereich über dem Text des Blattes bzw. darunter
            self.bereich = (0.0, max(self.rect.bottom, mm_to_px(p.margin_top_mm)))
        else:
            self.bereich = (min(self.rect.y, mm_to_px(p.height_mm - p.margin_bottom_mm)), mm_to_px(p.height_mm))
        self.stellen = [0]
        for t in self.teile:
            self.stellen.append(self.stellen[-1] + len(t))

    def laenge(self) -> int:
        """Länge des Bearbeitungstextes."""
        return len(self.text)

    def anzeige(self, von: int, bis: int) -> str:
        """Was das Blatt für die Stellen ``von`` bis ``bis`` zeigt (Felder als ihre Zahl)."""
        return "".join(self.teile[von:bis])

    def _stelle(self, d: int) -> int:
        """Stelle im Bearbeitungstext zur Stelle ``d`` im gezeigten Text (in einem Feld: dessen nähere Grenze)."""
        return min(range(len(self.stellen)), key=lambda i: abs(self.stellen[i] - d))

    def enthaelt(self, x: float, y: float) -> bool:
        """Ob der Punkt im Kopf- bzw. Fußbereich des Blattes liegt (über bzw. unter seinem Text)."""
        return self.bereich[0] <= y <= self.bereich[1]

    def felder(self) -> list[Rect]:
        """Die Flächen der Felder, die als Zahl erscheinen (Seitennummer, Seitenanzahl)."""
        return [r for i, c in enumerate(self.text) if self.teile[i] not in (c, "\t") for r in self.auswahl(i, i + 1)]

    def marke(self, pos: int) -> Rect | None:
        """Die Schreibmarke vor der Stelle ``pos``."""
        if not self.satz.zeilen:
            return None
        d = self.stellen[max(0, min(pos, len(self.text)))]
        zi = self.satz.zeile_von(d)
        z = self.satz.zeilen[zi]
        return Rect(self.rect.x + self.satz.cursor_x(d, zi), self.rect.y + z.y, CURSOR_BREITE, z.hoehe)

    def auswahl(self, von: int, bis: int) -> list[Rect]:
        """Die Flächen der Markierung zwischen zwei Stellen, je Zeile."""
        a, e = sorted((self.stellen[max(0, min(von, len(self.text)))], self.stellen[max(0, min(bis, len(self.text)))]))
        aus = []
        for zi, z in enumerate(self.satz.zeilen):
            s, t = max(a, z.box.start), min(e, z.ende)
            if s < t:
                aus += [Rect(self.rect.x + x1, self.rect.y + z.y, x2 - x1, z.hoehe) for x1, x2 in self.satz.auswahl_x(s, t, zi) if x2 > x1]
        return aus

    def treffer(self, x: float, y: float) -> int:
        """Die Stelle unter dem Punkt."""
        return self._stelle(self.satz.treffer(x - self.rect.x, y - self.rect.y))

    def nachbarzeile(self, pos: int, schritt: int) -> int:
        """Die Stelle in der Zeile darüber (``schritt`` -1) oder darunter (1) auf gleicher Höhe; am Rand bleibt sie."""
        d = self.stellen[max(0, min(pos, len(self.text)))]
        zi = self.satz.zeile_von(d)
        ziel = zi + schritt
        if not 0 <= ziel < len(self.satz.zeilen):
            return pos
        return self._stelle(self.satz.treffer(self.satz.cursor_x(d, zi), self.satz.zeilen[ziel].y + 0.1))

    def zeilenrand(self, pos: int, ende: bool) -> int:
        """Anfang oder Ende der Zeile, in der die Stelle steht (vor einem Zeilenumbruch)."""
        d = self.stellen[max(0, min(pos, len(self.text)))]
        z = self.satz.zeilen[self.satz.zeile_von(d)] if self.satz.zeilen else None
        if z is None:
            return pos
        if not ende:
            return self._stelle(z.box.start)
        rand = z.ende
        if rand > z.box.start and z is not self.satz.zeilen[-1] and self.satz.text[rand - 1:rand] in ("\n", " "):     # vor dem Umbruch, nicht dahinter
            rand -= 1
        return self._stelle(rand)
