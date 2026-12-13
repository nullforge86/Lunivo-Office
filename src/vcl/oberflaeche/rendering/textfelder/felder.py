"""Felder einfügen (Einfügen ▸ Schnellbausteine ▸ Felder …) wie in Kays Vorlage: Feldnamen, Feldfunktionen und Assistent.
Der Text ist das Feldergebnis, die Feldanweisung steht in ``P_FELD`` und geht als echtes Feld ins DOCX (das Textprogramm rechnet es dort neu).
Keine Oberfläche.

    anweisung = vorgabe("Seite")                         # "PAGE"
    text = ergebnis(anweisung, kontext)                  # "3"
    feld_einfuegen(ed, anweisung, text)
    kontext = kontext_sammeln(ed, autor="Kay")           # Seite, Seitenzahlen, Textmarken, Tabellenzahlen, Formatvorlagen …

Formel (``= …``): + − * / ^, Klammern, Zahlen (Komma oder Punkt), Textmarken, ABOVE/BELOW/LEFT/RIGHT in Tabellen und die Funktionen
aus ``FUNKTIONEN``; ``\\# "0,00"`` gibt das Zahlenformat vor.
"""
from __future__ import annotations

import math
import re

from PySide6.QtCore import QDate, QDateTime, QLocale, QTime
from writer.funktionen import bearbeiten as _bearbeiten
from writer.anbindung import ohne_schalter as kernfunktion
from writer.anbindung import zahl_text
from writer.referenzwerkzeuge.steuerung import feld_ergebnis
import writer.referenzwerkzeuge.steuerung as RW


# Feldname (wie in der Vorlage) → (Beschreibung, Feldanweisung zu Beginn)
FELDER = {
    "Formel": ("Berechnet das Ergebnis eines Ausdrucks (in Tabellen auch mit ABOVE, LEFT …).", "="),
    "Hyperlink": ("Fügt einen Link zu einer Datei oder Webseite ein.", 'HYPERLINK ""'),
    "Seite": ("Die Nummer der aktuellen Seite.", "PAGE"),
    "PageRef": ("Die Seitenzahl einer Textmarke.", "PAGEREF"),
    "SectionPages": ("Die Zahl der Seiten im aktuellen Abschnitt.", "SECTIONPAGES"),
    "Seq": ("Eine fortlaufende Nummer (Abbildungen, Tabellen, Formeln).", "SEQ Abbildung \\* ARABIC"),
    "TC": ("Ein Eintrag für das Inhaltsverzeichnis; im Text unsichtbar.", 'TC "" \\l 1'),
    "Uhrzeit": ("Das aktuelle Datum oder die aktuelle Uhrzeit.", 'TIME \\@ "HH:mm"'),
    "PrintDate": ("Das Datum, an dem das Dokument zuletzt gedruckt wurde.", 'PRINTDATE \\@ "dd.MM.yyyy"'),
    "TOC": ("Ein Inhaltsverzeichnis aus den Überschriften.", 'TOC \\o "1-3" \\h'),
    "NumPages": ("Die Zahl der Seiten im Dokument.", "NUMPAGES"),
    "Dokumentvariable": ("Der Wert einer Dokumentvariablen.", "DOCVARIABLE"),
    "Seriendruckfeld": ("Ein Feld aus der Empfängerliste des Seriendrucks.", "MERGEFIELD"),
    "StyleRef": ("Der Text des letzten Absatzes mit der gewählten Formatvorlage.", 'STYLEREF "Überschrift 1"'),
}

ZAHLENFORMATE = ["0", "0,00", "#.##0", "#.##0,00", "#.##0,00 €", "0 %", "0,00 %"]
FUNKTIONEN = ["ABS", "AND", "AVERAGE", "COUNT", "DEFINED", "FALSE", "IF", "INT", "MAX", "MIN", "MOD", "NOT", "OR", "PRODUCT",
              "ROUND", "SIGN", "SUM", "TRUE"]
BEREICHE = ["ABOVE", "BELOW", "LEFT", "RIGHT"]
SCHREIBWEISEN = [("ARABIC", "1, 2, 3, …"), ("ROMAN", "I, II, III, …"), ("roman", "i, ii, iii, …"), ("ALPHABETIC", "A, B, C, …"),
                 ("alphabetic", "a, b, c, …")]
DATUMSFORMATE = ["dd.MM.yyyy", "d. MMMM yyyy", "dddd, d. MMMM yyyy", "dd.MM.yy", "yyyy-MM-dd", "HH:mm", "HH:mm:ss",
                 "dd.MM.yyyy HH:mm"]
SEQ_KATEGORIEN = ["Abbildung", "Tabelle", "Formel"]
MERGEFORMAT = "\\* MERGEFORMAT"


def vorgabe(name: str) -> str:
    """Vorgabewert des Feldes."""
    return FELDER.get(name, ("", ""))[1]


# ---- Ergebnis ----------------------------------------------------------------------------------------------------------
def _schalter(anweisung: str, zeichen: str) -> str | None:
    """Wert eines Schalters aus der Feldanweisung."""
    m = re.search(r"\\" + re.escape(zeichen) + r'\s*"([^"]*)"', anweisung) or re.search(r"\\" + re.escape(zeichen) + r"\s*(\S+)", anweisung)
    return m.group(1) if m else None


def _ohne_schalter(anweisung: str) -> str:
    """Feldanweisung ohne Schalter."""
    return kernfunktion(anweisung)


def schreibweise(n: int, art: str | None) -> str:
    """Zahl in der gewünschten Schreibweise (römisch, alphabetisch …)."""
    return zahl_text(n, {"ROMAN": "roemisch", "roman": "roemisch_klein", "ALPHABETIC": "gross", "alphabetic": "klein"}.get(art or "", "arabisch"))


def zahl_formatieren(wert: float, muster: str | None) -> str:
    """Zahl nach einem Muster wie ``#.##0,00``, ``0 %`` (deutsche Schreibweise); ohne Muster so kurz wie möglich."""
    de = QLocale(QLocale.German, QLocale.Germany)
    if not muster:
        return de.toString(int(wert)) if float(wert).is_integer() else de.toString(wert, "g", 12)
    prozent = "%" in muster
    wert = wert * 100 if prozent else wert
    stellen = len(muster.split(",", 1)[1].rstrip(" %€").replace("#", "0")) if "," in muster else 0
    text = de.toString(round(wert, stellen), "f", stellen)
    if "." not in muster.split(",")[0]:
        text = text.replace(".", "")
    zusatz = muster[len(muster.rstrip(" %€")):]
    return text + zusatz


def _seitenzahl(wort: str, k: dict, art) -> str:
    """NUMPAGES / SECTIONPAGES."""
    return schreibweise(int(k.get("abschnittsseiten" if wort == "SECTIONPAGES" else "seiten", k.get("seiten", 1))), art)


def _zeitfeld(wort: str, roh: str, k: dict) -> str:
    """TIME / DATE / PRINTDATE."""
    muster = _schalter(roh, "@") or ("HH:mm" if wort == "TIME" else "dd.MM.yyyy")
    zeit = k.get("druckdatum") if wort == "PRINTDATE" else QDateTime.currentDateTime()
    return QLocale(QLocale.German, QLocale.Germany).toString(zeit, muster) if zeit is not None else "00.00.0000"


# Feldwort → Funktion(wort, roh, rest, art, kontext); nicht aufgeführte Worte (TC, TOC …) ergeben leeren Text
_FELD_ERGEBNIS = {
    "PAGE": lambda w, roh, rest, art, k: schreibweise(int(k.get("seite", 1)), art),
    "NUMPAGES": lambda w, roh, rest, art, k: _seitenzahl(w, k, art),
    "SECTIONPAGES": lambda w, roh, rest, art, k: _seitenzahl(w, k, art),
    "PAGEREF": lambda w, roh, rest, art, k: str(k.get("textmarken_seiten", {}).get(rest.split()[0] if rest else "", "")) or "Fehler! Textmarke nicht definiert.",
    "SEQ": lambda w, roh, rest, art, k: schreibweise(int(k.get("seq", {}).get(rest.split()[0] if rest else "Abbildung", 0)) + 1, art),
    "TIME": lambda w, roh, rest, art, k: _zeitfeld(w, roh, k),
    "DATE": lambda w, roh, rest, art, k: _zeitfeld(w, roh, k),
    "PRINTDATE": lambda w, roh, rest, art, k: _zeitfeld(w, roh, k),
    "HYPERLINK": lambda w, roh, rest, art, k: rest,
    "DOCVARIABLE": lambda w, roh, rest, art, k: str(k.get("variablen", {}).get(rest, "")),
    "MERGEFIELD": lambda w, roh, rest, art, k: f"«{rest}»" if rest else "",
    "STYLEREF": lambda w, roh, rest, art, k: str(k.get("stilref", {}).get(rest, "")) or "Fehler! Kein Text mit angegebener Formatvorlage im Dokument.",
}


def datum_text(fmt: str, sprache: str = "de_DE", tag: tuple[int, int, int] | None = None) -> str:
    """Datum im Format und in der Sprache: ohne ``tag`` jetzt, sonst dieser Tag (Jahr, Monat, Tag) mit der aktuellen Uhrzeit."""
    zeit = QDateTime.currentDateTime() if tag is None else QDateTime(QDate(*tag), QTime.currentTime())
    return QLocale(sprache).toString(zeit, fmt)


def ergebnis(anweisung: str, kontext: dict) -> str:
    """Feldanweisung über den Kern auswerten."""
    return feld_ergebnis(anweisung, kontext, _FELD_ERGEBNIS=_FELD_ERGEBNIS, _ohne_schalter=_ohne_schalter, _schalter=_schalter, formel=formel, zahl_formatieren=zahl_formatieren)


# ---- Formel ------------------------------------------------------------------------------------------------------------
_TOKEN = re.compile(r"\s*(?:(\d+(?:[.,]\d+)?)|([A-Za-zÄÖÜäöüß_][A-Za-z0-9ÄÖÜäöüß_]*)|(<=|>=|<>|[-+*/^(),;<>=%]))")


def formel(text: str, kontext: dict) -> float:
    """Ausdruck rechnen; ValueError bei Fehlern. Bereiche (ABOVE …) kommen aus ``kontext["bereiche"]``, Textmarken aus
    ``kontext["textmarken_werte"]``."""
    text = re.split(r"\\[#*]", text, maxsplit=1)[0]
    pos, toks = 0, []
    while pos < len(text):
        if text[pos:].strip() == "":
            break
        m = _TOKEN.match(text, pos)
        if not m:
            raise ValueError(text[pos:])
        toks.append(m.group(1) and ("zahl", float(m.group(1).replace(",", "."))) or m.group(2) and ("name", m.group(2))
                    or ("op", m.group(3)))
        pos = m.end()
    i = 0

    def nimm(op=None):
        """Nächstes Zeichen der Formel verbrauchen und prüfen."""
        nonlocal i
        if i >= len(toks) or (op is not None and toks[i] != ("op", op)):
            raise ValueError(op)
        i += 1
        return toks[i - 1]

    def schau():
        """Nächstes Zeichen ansehen, ohne es zu verbrauchen."""
        return toks[i] if i < len(toks) else ("ende", None)

    def vergleich():
        """Vergleichsausdruck auswerten."""
        a = summe()
        while schau()[0] == "op" and schau()[1] in ("<", ">", "=", "<=", ">=", "<>"):
            o = nimm()[1]; b = summe()
            a = float({"<": a < b, ">": a > b, "=": a == b, "<=": a <= b, ">=": a >= b, "<>": a != b}[o])
        return a

    def summe():
        """Summen und Differenzen auswerten."""
        a = produkt()
        while schau() in (("op", "+"), ("op", "-")):
            o = nimm()[1]; b = produkt(); a = a + b if o == "+" else a - b
        return a

    def produkt():
        """Produkte und Quotienten auswerten."""
        a = potenz()
        while schau() in (("op", "*"), ("op", "/")):
            o = nimm()[1]; b = potenz()
            if o == "/" and b == 0:
                raise ValueError("Division durch null")
            a = a * b if o == "*" else a / b
        return a

    def potenz():
        """Potenzen auswerten."""
        a = einzeln()
        if schau() == ("op", "^"):
            nimm(); a = a ** potenz()
        return a

    def einzeln():
        """Zahl, Klammer, Vorzeichen oder Funktion auswerten."""
        if schau() == ("op", "-"):
            nimm(); return -einzeln()
        if schau() == ("op", "+"):
            nimm(); return einzeln()
        art, wert = nimm()
        if art == "zahl":
            v = wert
        elif art == "op" and wert == "(":
            v = vergleich(); nimm(")")
        elif art == "name":
            n = wert.upper()
            if schau() == ("op", "("):
                nimm("(")
                werte = []
                if schau() != ("op", ")"):
                    werte.extend(argument())
                    while schau() in (("op", ","), ("op", ";")):
                        nimm(); werte.extend(argument())
                nimm(")")
                v = _funktion(n, werte)
            elif n in ("TRUE", "FALSE"):
                v = 1.0 if n == "TRUE" else 0.0
            elif wert in kontext.get("textmarken_werte", {}):
                v = float(kontext["textmarken_werte"][wert])
            else:
                raise ValueError(wert)
        else:
            raise ValueError(wert)
        if schau() == ("op", "%"):
            nimm(); v /= 100
        return v

    def argument() -> list[float]:
        """Funktionsargument oder Zellbereich auswerten."""
        if schau()[0] == "name" and schau()[1].upper() in BEREICHE and (i + 1 >= len(toks) or toks[i + 1] != ("op", "(")):
            return [float(x) for x in kontext.get("bereiche", {}).get(nimm()[1].upper(), [])]
        return [vergleich()]

    if not toks:
        raise ValueError("leer")
    ergebnis_ = vergleich()
    if i != len(toks):
        raise ValueError("Rest")
    return ergebnis_


def _fehler(n: str):
    """Fehler zur Funktion auslösen."""
    raise ValueError(n)


# Name → (Zahl der Argumente oder None für beliebig viele, Rechnung)
_FUNKTION_TABELLE = {
    "SUM": (None, sum),
    "PRODUCT": (None, lambda w: math.prod(w) if w else 0.0),
    "AVERAGE": (None, lambda w: sum(w) / len(w) if w else _fehler("AVERAGE")),
    "COUNT": (None, lambda w: float(len(w))),
    "MAX": (None, lambda w: max(w) if w else 0.0),
    "MIN": (None, lambda w: min(w) if w else 0.0),
    "ABS": (1, lambda w: abs(w[0])),
    "INT": (1, lambda w: float(math.trunc(w[0]))),
    "SIGN": (1, lambda w: float((w[0] > 0) - (w[0] < 0))),
    "ROUND": (2, lambda w: float(round(w[0], int(w[1])))),
    "MOD": (2, lambda w: math.fmod(w[0], w[1]) if w[1] else _fehler("MOD")),
    "AND": (None, lambda w: float(all(w))),
    "OR": (None, lambda w: float(any(w))),
    "NOT": (1, lambda w: float(not w[0])),
    "IF": (3, lambda w: w[1] if w[0] else w[2]),
    "DEFINED": (None, lambda w: 1.0),
    "TRUE": (0, lambda w: 1.0),
    "FALSE": (0, lambda w: 0.0),
}


def _funktion(n: str, w: list[float]) -> float:
    """Formelfunktion mit den Werten berechnen."""
    anzahl, rechnen = _FUNKTION_TABELLE.get(n, (-1, None))
    if rechnen is None or (anzahl is not None and len(w) != anzahl):
        raise ValueError(n)
    return rechnen(w)


# ---- Kontext aus dem Dokument ------------------------------------------------------------------------------------------
def _zahl(text: str) -> float | None:
    """Zahl aus deutsch geschriebenem Zelltext."""
    t = text.strip().replace(".", "").replace(",", ".").rstrip(" %€")
    try:
        return float(t)
    except ValueError:
        return None


def tabellen_bereiche(ed) -> dict[str, list[float]]:
    """Zahlen über, unter, links und rechts der Zelle an der Schreibmarke (leer außerhalb von Tabellen)."""
    k = ed.tabelle_an_marke()
    if k is None:
        return {}
    t = k.tabelle
    r0, s0 = t.anker(k.zeile, k.spalte)

    def wert(r, s):
        """Zahlenwert der Zelle."""
        zelle = t.zelle(r, s)
        return _zahl(zelle.text)

    def reihe(zellen):
        """Zahlenwerte mehrerer Zellen."""
        return [v for v in (wert(r, s) for r, s in zellen) if v is not None]
    return {"ABOVE": reihe((r, s0) for r in range(r0)), "BELOW": reihe((r, s0) for r in range(r0 + 1, t.zeilen)),
            "LEFT": reihe((r0, s) for s in range(s0)), "RIGHT": reihe((r0, s) for s in range(s0 + 1, t.spalten))}


def kontext_sammeln(ed, autor: str = "", pfad: str = "") -> dict:
    """Werte für die Feldberechnung aus dem Dokument sammeln."""
    pos = ed.schreibmarke()
    vw = RW.verweise_befehle(ed.kennung)
    marken = vw.textmarken_liste(versteckte=False)
    text = _bearbeiten.rohtext(ed.kennung)
    try:
        seiten_marken = dict(zip([m.name for m in marken], ed.seiten_von([m.von for m in marken]))) if marken else {}
        seite = int(ed.seiten_von([pos])[0])
    except (ValueError, IndexError):                                  # ohne Seitenaufteilung (z. B. Weblayout)
        seiten_marken, seite = {}, 1
    werte = {m.name: v for m in marken if (v := _zahl(text[m.von:m.bis])) is not None}
    seq: dict[str, int] = {}
    for k in vw.beschriftungen_liste():
        if k.pos < pos:
            seq[k.label] = seq.get(k.label, 0) + 1
    stilref: dict[str, str] = {}
    for stelle, lv, titel in reversed(_bearbeiten.ueberschriften(ed.kennung)):          # die letzte Überschrift jeder Ebene vor der Schreibmarke
        if stelle <= pos:
            stilref.setdefault(f"Überschrift {lv}", titel)
    return {"seite": seite, "seiten": max(1, len(ed.ansicht.ergebnis().seiten)), "textmarken": [m.name for m in marken],
            "textmarken_seiten": seiten_marken, "textmarken_werte": werte, "seq": seq, "bereiche": tabellen_bereiche(ed),
            "stilref": stilref, "autor": autor, "pfad": pfad, "in_tabelle": ed.tabelle_an_marke() is not None}


def feld_einfuegen(ed, anweisung: str, text: str, versteckt: bool = False) -> None:
    """``versteckt``: ausgeblendeter Text (TC-Einträge stehen wie in Textprogrammen unsichtbar im Text)."""
    ed.ansicht._befehl(lambda: _bearbeiten.aenderung_feld_einfuegen(ed.kennung, anweisung, text, format={"versteckt": True} if versteckt else None))
