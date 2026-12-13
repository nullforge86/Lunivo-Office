"""Formular daten: aus ``vcl.oberflaeche.rendering.textfelder.formular`` herausgelöst."""
from __future__ import annotations
import json
import re
from datetime import date
from core.dokument import Position, Auswahl
from core.formatierung.farben import Farbe
from core.dokument.modell import offset_zu_position
from core.suche.textsuche import roh_text
from core.bearbeitung.sitzung import Bearbeitungssitzung


ARTEN = ("text", "auswahl", "datum", "kasten", "knopf")


KASTEN_LEER, KASTEN_VOLL = "☐", "☒"


AKTIONEN = ["Keine", "Drucken", "Als PDF exportieren", "Felder zurücksetzen"]


DATUMSFORMAT = "dd.MM.yyyy"


PLATZHALTER_FARBE = Farbe.GRAU
SCHATTIERUNG_FARBE = "#e6e6e6"                 # Hintergrund der Formularfelder bei „Formularfeld-Schattierung“
SCHATTIERUNG_SCHLUESSEL = "formularschattierung"   # in ``dokument.eigenschaften``: ob die Felder schattiert sind


def meta(art: str, name: str = "", **kw) -> dict:
    """Beschreibung eines Formularfeldes (Art, Name und weitere Werte) als Wörterbuch; leere Werte entfallen."""
    m = {"art": art, "name": name}
    m.update({k: v for k, v in kw.items() if v not in (None, "")})
    return m


def meta_text(m: dict) -> str:
    """Feldbeschreibung als kompakten JSON-Text."""
    return json.dumps(m, ensure_ascii=False, separators=(",", ":"))


def meta_lesen(s: str) -> dict | None:
    """Feldbeschreibung aus JSON-Text lesen; ``None`` bei Fehler."""
    try:
        m = json.loads(s)
        return m if isinstance(m, dict) and m.get("art") in ARTEN else None
    except (TypeError, ValueError):
        return None


_PLATZHALTER = {"auswahl": "Auswahl treffen", "datum": "Datum wählen"}      # Vorgabe je Art; sonst „Text eingeben“


def _anzeige(m: dict, wert: str | None) -> tuple[str, bool]:
    """(Text des Feldes, zeigt nur den Platzhalter) für ein neues Feld mit dem Wert ``wert``."""
    art = m["art"]
    if art == "kasten":
        return (KASTEN_VOLL if wert == "1" else KASTEN_LEER), False
    if art == "knopf":
        return f"  {m.get('aufschrift') or 'Schaltfläche'}  ", False
    vorgabe = _PLATZHALTER.get(art, "Text eingeben")
    if art == "auswahl" and wert is None and m.get("optionen") and not m.get("platzhalter"):
        return vorgabe, True
    return (wert or m.get("platzhalter") or vorgabe), not wert


def einfuegen(s, m: dict, wert: str | None = None) -> None:
    """Feld an der Schreibmarke (oder anstelle der Markierung) der Sitzung ``s`` einfügen."""
    text, leer = _anzeige(m, wert)
    with s.gruppe("Formularfeld"):
        s.text_einfuegen(text, format=_zeichenformat(m, leer, schattierung_an(s.dokument)))
        s.tippformat = {}                                  # was danach getippt wird, gehört nicht mehr zum Feld


def schattierung_an(dok) -> bool:
    """Ob die Formularfelder des Dokuments schattiert sind."""
    return bool(dok.eigenschaften.get(SCHATTIERUNG_SCHLUESSEL))


def _zeichenformat(m: dict, leer: bool = False, schattiert: bool = False) -> dict:
    """Das Zeichenformat eines Feldes im Dokumentmodell (``formular``: die Daten als Text)."""
    m = {k: v for k, v in m.items() if k != "leer"}
    fmt = {"formular": meta_text(dict(m, leer=True) if leer else m)}
    if leer:
        fmt["farbe"] = PLATZHALTER_FARBE
    if schattiert:
        fmt["marker"] = SCHATTIERUNG_FARBE
    if m["art"] == "knopf":
        fmt.update(fett=True, marker="#dee2e6")
    if m["art"] == "kasten":
        fmt["groesse_pt"] = 14.0
    return fmt


def bereiche(dok) -> list[tuple[int, int, dict]]:
    """[(von, bis, Feld-Daten)] aller Felder (Stellen im Rohtext); zusammenhängende Stücke mit gleichen Daten sind ein Feld."""
    out: list[list] = []
    n = 0
    for a in dok.absaetze():
        versatz = 0
        for x in a.inhalte:
            laenge = len(x.text) if hasattr(x, "text") else 1
            roh = x.format.get("formular")
            if roh:
                s = roh if isinstance(roh, str) else meta_text(roh)
                v, e = n + versatz, n + versatz + laenge
                if out and out[-1][1] == v and out[-1][2] == s:
                    out[-1][1] = e
                else:
                    out.append([v, e, s])
            versatz += laenge
        n += a.laenge + 1
    res = []
    for v, e, s in out:
        m = meta_lesen(s)
        if m:
            res.append((v, e, m))
    return res


def feld_an(dok, pos: int):
    """Formularfeld an der Textstelle ``pos`` als (von, bis, Beschreibung); ``None``, wenn dort keins steht."""
    for v, e, m in bereiche(dok):
        if v <= pos <= e:
            return v, e, m
    return None


def _auswahl(s, v: int, e: int):
    """Auswahl zwischen zwei Zeichenversätzen."""
    d = s.dokument
    return Auswahl(offset_zu_position(d, v), offset_zu_position(d, e))


def ersetzen(s, v: int, e: int, m: dict, text: str, leer: bool = False) -> None:
    """Den Text des Feldes (Stellen ``v`` bis ``e``) in der Sitzung ``s`` ersetzen."""
    s.ersetzen(text, _auswahl(s, v, e), format=_zeichenformat(m, leer, schattierung_an(s.dokument)))


def wert_von(s, v: int, e: int) -> str:
    """Text des Feldbereichs."""
    return s.text(_auswahl(s, v, e))


# Teile des ``DATUMSFORMAT`` → Name der Angabe; die Länge des Musters ist die Zahl ihrer Stellen
_DATUMSTEILE = (("yyyy", "jahr"), ("MM", "monat"), ("dd", "tag"))


def datum_text(jahr: int, monat: int, tag: int) -> str:
    """Der Tag als Text im Datumsformat der Formularfelder (``DATUMSFORMAT``)."""
    werte = {"jahr": jahr, "monat": monat, "tag": tag}
    text = DATUMSFORMAT
    for muster, name in _DATUMSTEILE:
        text = text.replace(muster, str(werte[name]).zfill(len(muster)))
    return text


def datum_lesen(text: str) -> tuple[int, int, int] | None:
    """(Jahr, Monat, Tag) aus einem Text im ``DATUMSFORMAT``; ``None``, wenn er keinen gültigen Tag nennt (z. B. den Platzhalter)."""
    muster = re.escape(DATUMSFORMAT)
    for teil, name in _DATUMSTEILE:
        muster = muster.replace(re.escape(teil), rf"(?P<{name}>\d{{1,{len(teil)}}})")
    treffer = re.fullmatch(muster, text.strip())
    if treffer is None:
        return None
    try:
        tag = date(int(treffer["jahr"]), int(treffer["monat"]), int(treffer["tag"]))
    except ValueError:
        return None
    return tag.year, tag.month, tag.day


def _mit_tag(m: dict, jahr: int, monat: int, tag: int) -> dict:
    """Die Felddaten mit dem Tag (``tag`` als ISO-Datum): so bleibt er lesbar, auch wenn das Feld ihn in einem eigenen ``format`` zeigt."""
    return dict(m, tag=date(jahr, monat, tag).isoformat())


def datum_einfuegen(s, m: dict, jahr: int, monat: int, tag: int, text: str = "") -> None:
    """Datumsfeld mit dem Tag an der Schreibmarke einfügen; ``text`` zeigt ihn im eigenen Format des Feldes, sonst gilt ``DATUMSFORMAT``."""
    einfuegen(s, _mit_tag(m, jahr, monat, tag), text or datum_text(jahr, monat, tag))


def datum_setzen(s, v: int, e: int, m: dict, jahr: int, monat: int, tag: int, text: str = "") -> None:
    """Den Tag in das Datumsfeld (Stellen ``v`` bis ``e``) eintragen; ``text`` wie bei ``datum_einfuegen``."""
    ersetzen(s, v, e, _mit_tag(m, jahr, monat, tag), text or datum_text(jahr, monat, tag))


def datum_von(s, v: int, e: int) -> tuple[int, int, int] | None:
    """Der Tag des Datumsfeldes als (Jahr, Monat, Tag): aus seinen Daten, sonst aus dem Text im ``DATUMSFORMAT``; ``None`` beim Platzhalter."""
    treffer = feld_an(s.dokument, v)
    m = treffer[2] if treffer else {}
    if m.get("tag") and not m.get("leer"):
        try:
            gesetzt = date.fromisoformat(m["tag"])
            return gesetzt.year, gesetzt.month, gesetzt.day
        except ValueError:
            pass
    return datum_lesen(wert_von(s, v, e))


def kasten_umschalten(s, v: int, e: int, m: dict) -> None:
    """Das Kontrollkästchen wechselt zwischen leer und angekreuzt."""
    voll = wert_von(s, v, e) == KASTEN_VOLL
    ersetzen(s, v, e, m, KASTEN_LEER if voll else KASTEN_VOLL)


def ist_leer(s, pos: int) -> bool:
    """Wahr, wenn das Feld an der Stelle noch seinen Platzhalter zeigt."""
    treffer = feld_an(s.dokument, pos)
    return bool(treffer and treffer[2].get("leer"))


def alle_zuruecksetzen(s) -> int:
    """Alle Felder der Sitzung ``s`` auf ihren Anfangswert (Platzhalter, leeres Kästchen) zurücksetzen. → Zahl der zurückgesetzten Felder."""
    zaehler = 0
    with s.gruppe("Felder zurücksetzen"):
        for v, e, m in reversed(bereiche(s.dokument)):
            if m["art"] == "kasten":
                s.ersetzen(KASTEN_LEER, _auswahl(s, v, e), format=_zeichenformat(m, False, schattierung_an(s.dokument)))
            elif m["art"] in ("text", "auswahl", "datum"):
                ph = m.get("platzhalter") or {"text": "Text eingeben", "auswahl": "Auswahl treffen", "datum": "Datum wählen"}[m["art"]]
                s.ersetzen(ph, _auswahl(s, v, e), format=_zeichenformat(m, True, schattierung_an(s.dokument)))
            else:
                continue
            zaehler += 1
    return zaehler


def schattierung_setzen(s, an: bool) -> int:
    """Die Felder der Sitzung ``s`` hell hinterlegen (``an``) oder die Hinterlegung entfernen; gilt auch für später eingefügte Felder.
    Schaltflächen behalten ihre eigene Hinterlegung. → Zahl der geänderten Felder."""
    zaehler = 0
    with s.gruppe("Formularfeld-Schattierung"):
        s.dokument.eigenschaften[SCHATTIERUNG_SCHLUESSEL] = bool(an)
        for v, e, m in bereiche(s.dokument):
            if m["art"] == "knopf":
                continue
            for a, von, bis in s._stuecke(offset_zu_position(s.dokument, v), offset_zu_position(s.dokument, e)):
                s.zeichenformat_anwenden({"marker": SCHATTIERUNG_FARBE if an else None}, Auswahl(Position(a.id, von), Position(a.id, bis)))
            zaehler += 1
    return zaehler


def daten(dok) -> list[tuple[str, str]]:
    """[(Name, Wert)] aller Felder mit Wert (ohne Platzhalter und Schaltflächen)."""
    text = roh_text(dok)
    out = []
    for v, e, m in bereiche(dok):
        if m["art"] == "knopf" or m.get("leer"):
            continue
        w = text[v:e]
        out.append((m.get("name") or m["art"], "ja" if (m["art"] == "kasten" and w == KASTEN_VOLL) else
                    ("" if m["art"] == "kasten" else w)))
    return out


def nur_formulardaten(dok) -> int:
    """„Nur Formulardaten drucken“ in der KOPIE ``dok``: Text außerhalb der Felder wird unsichtbar, Bilder entfallen. → Zahl der Felder."""
    s = Bearbeitungssitzung(dok)
    for oid in list(dok.objekte):
        s.objekt_entfernen(oid)
    felder = bereiche(dok)
    ende = sum(a.laenge + 1 for a in dok.absaetze()) - 1
    frei, pos = [], 0
    for v, e, _m in sorted(felder):
        if v > pos:
            frei.append((pos, v))
        pos = max(pos, e)
    frei.append((pos, max(pos, ende)))
    for v, e in reversed(frei):
        if e > v:
            for a, von, bis in s._stuecke(offset_zu_position(dok, v), offset_zu_position(dok, e)):
                s.zeichenformat_anwenden({"farbe": "#00000000", "marker": None, "unterstrichen": None}, Auswahl(Position(a.id, von), Position(a.id, bis)))
    return len(felder)
