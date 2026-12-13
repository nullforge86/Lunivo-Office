"""Beschriftungen („Abbildung 1: Text“): Nummern, Liste der Beschriftungen und Einfügen. Alles wirkt über die Bearbeitungssitzung auf das Dokumentmodell; Stellen im
Text sind Zeichenstellen des Rohtextes (Absätze durch ein Zeichen getrennt, wie ``textCursor().position()``)."""
from __future__ import annotations

import re

from core.dokument import Auswahl, Lauf, Position
from core.listen import nummer_text

# Zahlschreibweise der Beschriftung (core/text/zahlformat.py) ↔ Zahlenart des Modells ↔ Schalter des Felds SEQ
SEQ_FORMAT = {"arabisch": "ARABIC", "gross": "ALPHABETIC", "klein": "alphabetic", "roemisch": "ROMAN", "roemisch_klein": "roman"}
ZAHLENART = {"arabisch": "dezimal", "gross": "gross", "klein": "klein", "roemisch": "roem_gross", "roemisch_klein": "roem_klein"}


def seq_format(anweisung: str) -> str:
    """Zahlschreibweise aus einer Feldanweisung ``SEQ Abbildung \\* ROMAN`` (Vorgabe arabisch)."""
    m = re.search(r"\\\*\s*(\w+)", anweisung)
    if m:
        for k, v in SEQ_FORMAT.items():
            if v == m.group(1):
                return k
    return "arabisch"


def seq_lauf(a):
    """(Versatz, Lauf) des SEQ-Feldes eines Absatzes, sonst ``None``."""
    versatz = 0
    for x in a.inhalte:
        n = len(x.text) if isinstance(x, Lauf) else 1
        if isinstance(x, Lauf) and str(x.format.get("feld", "")).upper().startswith("SEQ"):
            return versatz, x
        versatz += n
    return None


def beschriftungen_liste(k) -> list[dict]:
    """[{label, text, pos, block}] — die Beschriftungsabsätze in Dokumentreihenfolge (``pos``: Stelle im Rohtext, ``block``: Id des Absatzes)."""
    d = k.sitzung.dokument
    aus, n = [], 0
    for a in d.absaetze():
        if a.format.get("beschriftung") and a.text().strip():
            aus.append({"label": a.format["beschriftung"], "text": a.text().strip(), "pos": n, "block": a.id})
        n += a.laenge + 1
    return aus


def naechste_nummer(k, label: str, zahl: str = "arabisch", kapitel: int = 0, trenner: str = "-") -> str:
    """Nummer, die eine neue Beschriftung ``label`` an der Schreibmarke bekäme (für die Anzeige im Fenster); mit ``kapitel`` (Überschriftsebene)
    samt Kapitelnummer davor („2-1“), gezählt nur im Kapitel der Schreibmarke."""
    pos = k.position()
    vorher = [b for b in beschriftungen_liste(k) if b["label"] == label and b["pos"] < pos]
    if not kapitel:
        return nummer_text(ZAHLENART.get(zahl, "dezimal"), len(vorher) + 1)
    staende = k.sitzung.kapitelstaende()
    nummern, grenzen = staende.get(k.sitzung.auswahl.kopf.absatz_id, ((("0",) * kapitel), (0,) * kapitel))
    n = 1 + sum(1 for b in vorher if b["block"] in staende and staende[b["block"]][1][kapitel - 1] == grenzen[kapitel - 1])
    return f"{nummern[kapitel - 1]}{trenner}{nummer_text(ZAHLENART.get(zahl, 'dezimal'), n)}"


def beschriftung_einfuegen(k, label: str, text: str, oben: bool = False, *, nach: str | None = None,
                           ohne_bezeichnung: bool = False, zahl: str = "arabisch", ohne_abstand: bool = False, kapitel: int = 0,
                           trenner: str = "-") -> None:
    """Beschriftung „Abbildung 1: Text“ unter (``oben``: über) dem Objekt oder Absatz. ``nach`` ersetzt „: Text“ durch genau diesen
    Text hinter der Nummer, ``ohne_bezeichnung`` lässt „Abbildung “ weg, ``ohne_abstand`` das Leerzeichen vor der Nummer („Abbildung1“),
    ``zahl`` ist die Schreibweise der Nummer, ``kapitel`` (Überschriftsebene) und ``trenner`` stellen ihr die Kapitelnummer voran („Abbildung 2-1“)."""
    s = k.sitzung
    t = k.tabelle_an_marke()
    if t is not None:
        block = t.id
    else:
        block = s.auswahl.kopf.absatz_id
    schluss = nach if nach is not None else (": " + text if text else "")

    def f(sitz):
        """Beschriftung als einen Schritt einfügen."""
        with sitz.gruppe("Beschriftung"):
            neu = sitz.beschriftung_einfuegen(label, "", block, davor=oben, zahlenart=ZAHLENART.get(zahl, "dezimal"), kapitel=kapitel, trenner=trenner)
            a = sitz._absatz(neu)
            if ohne_bezeichnung:                                    # „Abbildung “ vor der Nummer weglassen
                sitz.loeschen(Auswahl(Position(neu, 0), Position(neu, len(label) + 1)))
            elif ohne_abstand:                                      # „Abbildung1“: das Leerzeichen vor der Nummer weglassen
                sitz.loeschen(Auswahl(Position(neu, len(label)), Position(neu, len(label) + 1)))
            if schluss:
                sitz.text_einfuegen(schluss, Position(neu, sitz._absatz(neu).laenge))
            sitz.absatzformat_anwenden({"abstand_vor": 4 / 0.75, "abstand_nach": 8 / 0.75}, absatz_ids=[neu])
            sitz.zeichenformat_anwenden({"kursiv": True, "groesse_pt": 9.0, "farbe": "#44546a"}, Auswahl(Position(neu, 0), Position(neu, sitz._absatz(neu).laenge)))
            sitz.setze_auswahl(Position(neu, sitz._absatz(neu).laenge))
    k.aendern(f)


def beschriftungen_nummerieren(k) -> None:
    """Alle Beschriftungen neu nummerieren."""
    k.aendern(lambda s: s.beschriftungen_nummerieren())
