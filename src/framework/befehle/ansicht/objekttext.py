"""Schreiben im Text eines frei positionierten Objekts (Textfeld, Form, WordArt) oder einer Kopf-/Fußzeile auf dem Blatt anhand der Kennung. Schreibmarke und Markierung gehören zum
Bearbeitungsstand der Ansicht; Satz, Lage und Treffer rechnet der Kern (``ObjektTextLage``), jede Änderung ist ein Schritt der Sitzung (getippte
Zeichen im selben Objekt sind ein Rückgängig). Stellen zählen im Gesamttext des Objekts (Absätze durch ``\\n`` getrennt), in einer Kopf-/Fußzeile
im Bearbeitungstext (jedes Feld ein Zeichen, ``KopfFussLage``)."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from framework.schnittstellen.datentypen import Daten, fest
from framework.befehle.ansicht.layout import _ergebnis, _layout, _sitzung
from framework.zeichnen import wordart_bild
from core.bearbeitung.protokoll import BearbeitungsFehler
from core.dokument.kopf_fusszeilen import bearbeitungstext, speichertext
from core.formatierung.farben import Farbe
from core.layout.drucklayout.ausgabe import ZEICHEN_SCHLUESSEL, anzeige_laeufe, laeufe_text, png_bytes, richtung_anwenden
from core.layout.drucklayout.fluss import FELD_GRUND, KopfFussLage
from core.layout.drucklayout.seitenausgabe import ObjektTextLage, objekt_auswahlfarbe
from core.objekte.textfelder.modell import laeufe_einfuegen, laeufe_formatieren, laeufe_loeschen, laeufe_zusammen, lauf_format, wort_um, wortgrenze

TEXT_ARTEN = ("textfeld", "form", "wordart")
PNG_KOPF = b"\x89PNG\r\n\x1a\n"
ZEILEN_ARTEN = {"kopf": "kopfzeile", "fuss": "fusszeile"}             # Zone der Kopf-/Fußzeile → Art auf dem Blatt
_ZEILE_FORMAT = {"schrift": "family", "pt": "size_pt", "fett": "bold", "kursiv": "italic", "unter": "underline", "durch": "strike", "fuell": "color",
                 "hervor": "highlight"}                                # Schlüssel der Läufe → Format der Kopf-/Fußzeile


@dataclass(frozen=True)
class Objekttextstand:
    """Wo im Objekt geschrieben wird: ``anker``/``kopf`` der Markierung (gleich: nur die Schreibmarke), ``laenge`` des Gesamttextes, ``format``: das
    wirksame Zeichenformat an der Schreibmarke bzw. am Anfang der Markierung (Schlüssel der Läufe, ``fuell`` = Textfarbe; mit den Angaben des ganzen
    Objekts), ``markiert``: der markierte Text. In einer Kopf-/Fußzeile: ``objekt_id`` ``None``, ``art`` „kopfzeile“/„fusszeile“, das Format der Zeile."""
    objekt_id: int | None
    art: str
    anker: int
    kopf: int
    laenge: int
    format: Mapping[str, Daten]
    markiert: str


class _Schreiben:
    """Bearbeitungsstand: das Objekt, Anker und Kopf der Markierung, der zuletzt gerechnete Satz (Layoutstand, Lage, Seite). ``zeile``: beim
    Schreiben in einer Kopf-/Fußzeile (Abschnitt, Feld der Seiteneinrichtung, Blatt, Zone), dann ist ``objekt_id`` ``None``."""

    def __init__(self, objekt_id: int | None, anker: int, kopf: int, zeile: tuple[int, str, int, str] | None = None):
        """Stand anlegen."""
        self.objekt_id, self.anker, self.kopf, self.zeile = objekt_id, anker, kopf, zeile
        self.lage: tuple | None = None


def _innen(o) -> dict:
    """Die Angaben des Textes (``daten`` der Objektangabe) als eigene Kopie."""
    d = o.daten.get("daten")
    return dict(d) if isinstance(d, dict) else {}


def _laeufe(d: dict) -> list[dict]:
    """Der ganze Text des Objekts als Läufe."""
    return [dict(r) for r in (d.get("laeufe") or [{"t": str(d.get("text") or "")}])]


def _zeile(kennung: int, st: _Schreiben):
    """Die Kopf-/Fußzeile, in der geschrieben wird (aus der Seiteneinrichtung ihres Abschnitts); ``None``, wenn es den Abschnitt nicht mehr gibt."""
    abschnitte = _sitzung(kennung).dokument.abschnitte
    return getattr(abschnitte[st.zeile[0]].seite, st.zeile[1]) if st.zeile[0] < len(abschnitte) else None


def _text(kennung: int, st: _Schreiben) -> str | None:
    """Der ganze Text, in dem geschrieben wird; ``None``, wenn es das Objekt (mit Text) oder die Zeile nicht mehr gibt."""
    if st.zeile is not None:
        z = _zeile(kennung, st)
        return None if z is None else bearbeitungstext(z.text)
    o = _sitzung(kennung).dokument.objekte.get(st.objekt_id)
    return None if o is None or o.art not in TEXT_ARTEN else laeufe_text(_laeufe(_innen(o)))


def _text_laeufe(kennung: int, st: _Schreiben) -> list[dict]:
    """Der ganze Text als Läufe (eine Kopf-/Fußzeile hat ein Format für die ganze Zeile: ein Lauf)."""
    if st.zeile is not None:
        return [{"t": _text(kennung, st) or ""}]
    return _laeufe(_innen(_sitzung(kennung).dokument.objekte[st.objekt_id]))


def _stand(kennung: int) -> _Schreiben | None:
    """Der Bearbeitungsstand, sofern es den Text noch gibt; Anker und Kopf bleiben im Text (nach Rückgängig kann er kürzer sein)."""
    l = _layout(kennung)
    st = l.objekttext
    if st is None:
        return None
    text = _text(kennung, st)
    if text is None:
        l.objekttext = None
        return None
    st.anker, st.kopf = min(st.anker, len(text)), min(st.kopf, len(text))
    return st


def _lage(kennung: int, st: _Schreiben) -> ObjektTextLage | None:
    """Der gesetzte Text des Objekts auf seiner Seite (neu gerechnet, sobald sich das Layout ändert)."""
    l, erg = _layout(kennung), _ergebnis(kennung)
    if st.lage is not None and st.lage[0] == l.stand:
        return st.lage[1]
    if st.zeile is not None:
        blatt = st.zeile[2]
        if not 0 <= blatt < len(erg.seiten):
            return None
        lage = KopfFussLage(l.rechner.engine, _sitzung(kennung).dokument, erg, blatt, ZEILEN_ARTEN[st.zeile[3]])
        st.lage = (l.stand, lage, blatt)
        return lage
    ort = erg.objekte.get(st.objekt_id)
    if ort is None:
        return None
    o = _sitzung(kennung).dokument.objekte[st.objekt_id]
    lage = ObjektTextLage(o.art, dict(o.daten), o.breite, o.hoehe, ort[1], l.rechner.engine)
    st.lage = (l.stand, lage, ort[0])
    return lage


def _wordart_felder(dok, o, d: dict) -> dict:
    """Neues Bild der WordArt nach geändertem Text: gleicher Maßstab wie das alte Bild, die Größe folgt dem Text."""
    w, h, roh = wordart_bild(d)
    alt = dok.ressourcen.get(o.ressource) if o.ressource else None
    alt_b = int.from_bytes(alt[16:20], "big") if alt and alt[:8] == PNG_KOPF else w
    return {"breite": o.breite * w / max(1, alt_b), "hoehe": o.breite * h / max(1, alt_b), "bilddaten": png_bytes(w, h, roh)}


def _schreiben(kennung: int, st: _Schreiben, laeufe: list[dict], tippen: bool = False, **angaben: Daten) -> bool:
    """Den neuen Text (und Angaben des ganzen Textes, ``None`` streicht) ins Objekt bzw. in die Kopf-/Fußzeile: ein Schritt der Sitzung."""
    s = _sitzung(kennung)
    if st.zeile is not None:
        try:
            s.kopf_fuss_text_setzen(st.zeile[0], st.zeile[1], speichertext(laeufe_text(laeufe)), tippen=tippen)
        except BearbeitungsFehler:
            return False
        return True
    o = s.dokument.objekte[st.objekt_id]
    d = _innen(o)
    laeufe = laeufe_zusammen(laeufe)
    d["text"] = laeufe_text(laeufe)
    if any(len(r) > 1 for r in laeufe):
        d["laeufe"] = laeufe
    else:
        d.pop("laeufe", None)
    for k, v in angaben.items():
        if v is None:
            d.pop(k, None)
        else:
            d[k] = v
    d.pop("gezeigt", None)                                             # Kopf einer Kette: zeigt beim Schreiben den ganzen Text (verteilt wird danach)
    d.pop("gezeigt_laeufe", None)
    felder: dict = {"daten": {**dict(o.daten), "daten": d}}
    if o.art == "wordart":
        felder.update(_wordart_felder(s.dokument, o, d))
    try:
        s.objekttext_setzen(st.objekt_id, tippen=tippen, **felder)
    except BearbeitungsFehler:
        return False
    return True


# ---- Beginn und Ende -----------------------------------------------------------------------------------------------------------------------------
def objekttext_beginnen(kennung: int, objekt_id: int, alles: bool = False) -> bool:
    """Im Text des Objekts schreiben: die Schreibmarke ans Ende (``alles``: den ganzen Text markieren). → False bei einem Objekt ohne eigenen Text
    (anderer Art oder Folgefeld einer Verknüpfung)."""
    o = _sitzung(kennung).dokument.objekte.get(objekt_id)
    if o is None or o.art not in TEXT_ARTEN or _innen(o).get("von"):
        return False
    n = len(laeufe_text(_laeufe(_innen(o))))
    _layout(kennung).objekttext = _Schreiben(objekt_id, 0 if alles else n, n)
    return True


def kopffusstext_beginnen(kennung: int, blatt: int, zone: str) -> bool:
    """Auf dem Blatt ``blatt`` (ab 0) in der Kopf- (``kopf``) oder Fußzeile (``fuss``) schreiben, die es trägt (erste Seite anders, gerade Seiten
    anders); die Schreibmarke ans Ende."""
    erg = _ergebnis(kennung)
    if zone not in ZEILEN_ARTEN or not 0 <= blatt < len(erg.seiten):
        return False
    s = erg.seiten[blatt]
    erste = next(x.index for x in erg.seiten if x.abschnitt == s.abschnitt)
    art = s.einrichtung.kopf_fuss_art(s.index - erste + 1, s.nummer)
    st = _Schreiben(None, 0, 0, (s.abschnitt, (art + "_" if art else "") + ("header" if zone == "kopf" else "footer"), blatt, zone))
    text = _text(kennung, st)
    if text is None:
        return False
    st.anker = st.kopf = len(text)
    _layout(kennung).objekttext = st
    return True


def kopffusstext_laufend(kennung: int) -> str | None:
    """Zone (``kopf``/``fuss``), solange in einer Kopf-/Fußzeile geschrieben wird, sonst ``None``."""
    st = _stand(kennung)
    return None if st is None or st.zeile is None else st.zeile[3]


def objekttext_beenden(kennung: int) -> int | None:
    """Das Schreiben im Objekt bzw. in der Kopf-/Fußzeile beenden (Leerzeilen am Rand der Zeile fallen weg). → Id des Objekts, in dem geschrieben
    wurde, sonst ``None``."""
    st = _stand(kennung)
    if st is not None and st.zeile is not None:
        text = _text(kennung, st)
        if text != text.strip("\n"):
            _schreiben(kennung, st, [{"t": text.strip("\n")}], tippen=True)
    _layout(kennung).objekttext = None
    return None if st is None else st.objekt_id


def objekttext_laufend(kennung: int) -> int | None:
    """Id des Objekts, in dem gerade geschrieben wird, sonst ``None``."""
    st = _stand(kennung)
    return None if st is None else st.objekt_id


def objekttext_stand(kennung: int) -> Objekttextstand | None:
    """Wo und mit welchem Format im Objekt geschrieben wird; ``None``, wenn nicht."""
    st = _stand(kennung)
    if st is None:
        return None
    a, e = sorted((st.anker, st.kopf))
    if st.zeile is not None:
        text, lage = _text(kennung, st), _lage(kennung, st)
        fmt = _zeile(kennung, st).fmt
        lauf = {k: fmt[f] for k, f in _ZEILE_FORMAT.items() if fmt.get(f)}
        if lauf.get("unter"):
            lauf["unter"] = "einfach"
        if fmt.get("script") in ("sup", "sub"):
            lauf["hoch" if fmt["script"] == "sup" else "tief"] = True
        return Objekttextstand(None, ZEILEN_ARTEN[st.zeile[3]], st.anker, st.kopf, len(text), fest(lauf),
                               lage.anzeige(a, e) if lage is not None else speichertext(text[a:e]))
    o = _sitzung(kennung).dokument.objekte[st.objekt_id]
    d = _innen(o)
    laeufe = _laeufe(d)
    text = laeufe_text(laeufe)
    basis = {k: d[k] for k in ZEICHEN_SCHLUESSEL if d.get(k) is not None and not (o.art == "form" and k == "fuell")}
    if o.art == "form" and d.get("farbe"):                             # bei einer Form ist „fuell“ ihre Füllung, die Textfarbe steht in „farbe“
        basis["fuell"] = d["farbe"]
    if o.art == "wordart":                                             # WordArt ist ohne Angabe fett
        basis.setdefault("fett", True)
    fmt = {**basis, **lauf_format(laeufe, a + 1 if e > a else a)}
    return Objekttextstand(st.objekt_id, o.art, st.anker, st.kopf, len(text), fest(fmt), text[a:e])


# ---- Schreiben -----------------------------------------------------------------------------------------------------------------------------------
def objekttext_einfuegen(kennung: int, text: str) -> bool:
    """Text an der Schreibmarke einfügen (eine Markierung wird ersetzt); er erhält das Format an der Stelle."""
    st = _stand(kennung)
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace(" ", "\n")
    if st is None or not text:
        return False
    if st.zeile is not None:                                           # Felder in der Schreibweise des Textes ({PAGE} …) werden Felder der Zeile
        text = bearbeitungstext(text)
    laeufe = _text_laeufe(kennung, st)
    a, e = sorted((st.anker, st.kopf))
    neu = laeufe_einfuegen(laeufe_loeschen(laeufe, a, e), a, text, lauf_format(laeufe, a + 1 if e > a else a))
    if not _schreiben(kennung, st, neu, tippen=len(text) == 1 and text != "\n" and a == e):
        return False
    st.anker = st.kopf = a + len(text)
    return True


def objekttext_entfernen(kennung: int, rueckwaerts: bool, wort: bool = False) -> bool:
    """Die Markierung löschen, sonst das Zeichen (oder Wort) vor bzw. hinter der Schreibmarke."""
    st = _stand(kennung)
    if st is None:
        return False
    laeufe = _text_laeufe(kennung, st)
    text = laeufe_text(laeufe)
    a, e = sorted((st.anker, st.kopf))
    if a == e and rueckwaerts:
        if a == 0:
            return False
        a = wortgrenze(text, a, False) if wort else a - 1
    elif a == e:
        if e >= len(text):
            return False
        e = wortgrenze(text, e, True) if wort else e + 1
    if not _schreiben(kennung, st, laeufe_loeschen(laeufe, a, e)):
        return False
    st.anker = st.kopf = a
    return True


def objekttext_formatieren(kennung: int, aenderung: Mapping[str, Daten]) -> bool:
    """Zeichenformat (Schlüssel der Läufe: fett, kursiv, pt, ``fuell`` = Textfarbe …; ``None`` streicht die Angabe) auf die Markierung; ohne Markierung
    auf den ganzen Text (dann ist es eine Angabe des Objekts und gleiche Angaben der Läufe fallen weg; bei einer Form heißt die Textfarbe ``farbe``).
    → False, wenn nicht im Objekt geschrieben wird."""
    st = _stand(kennung)
    aenderung = {k: v for k, v in aenderung.items() if k in ZEICHEN_SCHLUESSEL}
    if st is None or not aenderung:
        return False
    if st.zeile is not None:                                           # die Zeile hat ein Format für den ganzen Text
        fmt = dict(_zeile(kennung, st).fmt)
        for k, v in aenderung.items():
            if k in ("hoch", "tief"):
                if v:
                    fmt["script"] = "sup" if k == "hoch" else "sub"
                elif fmt.get("script") == ("sup" if k == "hoch" else "sub"):
                    fmt.pop("script")
            elif k in _ZEILE_FORMAT and v in (None, False, ""):
                fmt.pop(_ZEILE_FORMAT[k], None)
            elif k in _ZEILE_FORMAT:
                fmt[_ZEILE_FORMAT[k]] = bool(v) if k in ("fett", "kursiv", "unter", "durch") else v
        try:
            _sitzung(kennung).kopf_fuss_setzen(st.zeile[0], st.zeile[1], fmt=fmt)
        except BearbeitungsFehler:
            return False
        return True
    o = _sitzung(kennung).dokument.objekte[st.objekt_id]
    laeufe = _laeufe(_innen(o))
    a, e = sorted((st.anker, st.kopf))
    if a != e:
        return _schreiben(kennung, st, laeufe_formatieren(laeufe, a, e, aenderung))
    laeufe = laeufe_formatieren(laeufe, 0, len(laeufe_text(laeufe)), {k: None for k in aenderung})
    return _schreiben(kennung, st, laeufe, **{("farbe" if o.art == "form" and k == "fuell" else k): v for k, v in aenderung.items()})


# ---- Schreibmarke und Markierung -----------------------------------------------------------------------------------------------------------------
def objekttext_bewegen(kennung: int, art: str, auswaehlen: bool = False) -> bool:
    """Die Schreibmarke bewegen (links, rechts, wort_links, wort_rechts, hoch, runter, zeilenanfang, zeilenende, anfang, ende, seite_hoch,
    seite_runter); mit ``auswaehlen`` bleibt der Anker stehen."""
    st = _stand(kennung)
    if st is None:
        return False
    text = _text(kennung, st)
    a, e = sorted((st.anker, st.kopf))
    if a != e and not auswaehlen and art in ("links", "rechts"):        # ohne Umschalt fällt die Markierung auf ihren Rand zusammen
        st.anker = st.kopf = a if art == "links" else e
        return True
    k, lage = st.kopf, _lage(kennung, st)
    if art == "links":
        k = max(0, k - 1)
    elif art == "rechts":
        k = min(len(text), k + 1)
    elif art in ("wort_links", "wort_rechts"):
        k = wortgrenze(text, k, art == "wort_rechts")
    elif art in ("hoch", "runter") and lage is not None:
        k = lage.nachbarzeile(k, -1 if art == "hoch" else 1)
    elif art in ("zeilenanfang", "zeilenende") and lage is not None:
        k = lage.zeilenrand(k, art == "zeilenende")
    elif art in ("anfang", "seite_hoch"):
        k = 0
    elif art in ("ende", "seite_runter"):
        k = len(text)
    st.kopf = max(0, min(k, len(text)))
    if not auswaehlen:
        st.anker = st.kopf
    return True


def objekttext_alles(kennung: int) -> bool:
    """Den ganzen Text des Objekts markieren."""
    st = _stand(kennung)
    if st is None:
        return False
    st.anker, st.kopf = 0, len(_text(kennung, st))
    return True


def objekttext_klicken(kennung: int, seite: int, x: float, y: float, auswaehlen: bool = False, ziehen: bool = False) -> bool:
    """Klick (oder Ziehen mit gedrückter Taste, ``ziehen``) an den Punkt der Seite: die Schreibmarke an die Stelle darunter; mit ``auswaehlen``
    bleibt der Anker stehen. → False, wenn der Klick nicht ins Objekt trifft (dann endet das Schreiben beim Aufrufer)."""
    st = _stand(kennung)
    lage = None if st is None else _lage(kennung, st)
    if lage is None or seite != st.lage[2] or not (ziehen or lage.enthaelt(x, y)):
        return False
    st.kopf = lage.treffer(x, y)
    if not (auswaehlen or ziehen):
        st.anker = st.kopf
    return True


def objekttext_wort(kennung: int, seite: int, x: float, y: float) -> bool:
    """Doppelklick in den Text des Objekts (der Kopf-/Fußzeile): das Wort am Punkt markieren. → False außerhalb."""
    if not objekttext_klicken(kennung, seite, x, y):
        return False
    st = _stand(kennung)
    st.anker, st.kopf = wort_um(_text(kennung, st), st.kopf)
    return True


def _ueberlagerung_im_objekt(kennung: int, auswahlfarbe: tuple) -> tuple | None:
    """Für die Überlagerung der Ansicht: ((Seite, Rechteck) der Schreibmarke oder ``None``, Seite → Rechtecke der Markierung, Farbe der Markierung
    – ``auswahlfarbe``, auf dunkler Füllung ein dunkler Schleier –, Seite → (Art, Rechteck, Farbe) des grauen Grundes der Felder einer
    Kopf-/Fußzeile); ``None``, wenn nicht im Objekt bzw. in der Zeile geschrieben wird."""
    st = _stand(kennung)
    if st is None:
        return None
    lage = _lage(kennung, st)
    if lage is None:
        return None, {}, auswahlfarbe, {}
    seite = st.lage[2]
    r = lage.marke(st.kopf)
    if st.zeile is not None:
        farbe, felder = auswahlfarbe, [("kommentar", f, FELD_GRUND) for f in lage.felder()]
    else:
        o = _sitzung(kennung).dokument.objekte[st.objekt_id]
        farbe, felder = objekt_auswahlfarbe(o.art, dict(o.daten), o.breite, o.hoehe, auswahlfarbe), []
    return ((None if r is None else (seite, r)), ({seite: lage.auswahl(st.anker, st.kopf)} if st.anker != st.kopf else {}), farbe,
            ({seite: felder} if felder else {}))
