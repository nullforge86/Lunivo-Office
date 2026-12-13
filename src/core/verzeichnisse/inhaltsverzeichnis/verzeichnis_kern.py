"""Indexverarbeitung: Zeilen des Stichwortverzeichnisses aus Einträgen und Seitenzahlen, sortiert nach den Regeln der Sprache, eingezogen
oder fortlaufend (Untereinträge hinter dem Haupteintrag in derselben Zeile)."""
from __future__ import annotations

import unicodedata

INDEX_TYPEN = ("einzug", "fortlaufend")
INDEX_SPALTEN = (1, 4)                     # kleinste und größte Spaltenzahl des Stichwortverzeichnisses
# Sprache des Verzeichnisses: das Wort vor einem Querverweis und Buchstaben, die nach einem Grundbuchstaben eingeordnet werden
# (statt mit ihm gleich zu gelten wie „ä“ im Deutschen); (Grundbuchstabe, Buchstaben in ihrer Reihenfolge danach)
INDEX_SPRACHEN = {
    "de": ("Siehe", ()),
    "en-US": ("See", ()),
    "en-GB": ("See", ()),
    "fr": ("Voir", ()),
    "es": ("Véase", (("n", "ñ"),)),
    "it": ("Vedi", ()),
    "nl": ("Zie", ()),
    "pt": ("Ver", ()),
    "sv": ("Se", (("z", "åäö"),)),
    "fi": ("Katso", (("z", "åäö"),)),
    "da": ("Se", (("z", "æøå"),)),
    "nb": ("Se", (("z", "æøå"),)),
}
INDEX_VORGABE = {"typ": "einzug", "spalten": 1, "sprache": "de", "rechts": True, "fuell": ""}
TRENNER_SEITE = ", "                       # zwischen Eintrag und Seitenzahl, wenn sie nicht rechtsbündig steht
TRENNER_SIEHE = ". "                       # vor dem Querverweis „Siehe …“
TRENNER_HAUPT = ": "                       # fortlaufend: zwischen Haupt- und erstem Untereintrag
TRENNER_UNTER = "; "                       # fortlaufend: zwischen den Untereinträgen


def _sprache(sprache: str) -> tuple:
    """(Querverweiswort, eigene Buchstabenfolgen) der Sprache; eine unbekannte Sprache gilt wie die Vorgabe."""
    return INDEX_SPRACHEN.get(sprache, INDEX_SPRACHEN[INDEX_VORGABE["sprache"]])


def sortierschluessel(text: str, sprache: str) -> tuple:
    """Sortierschlüssel nach den Regeln der Sprache: ohne Groß-/Kleinschreibung und Akzente; eigene Buchstaben der Sprache (schwedisch
    „å“, „ä“, „ö“) stehen hinter ihrem Grundbuchstaben."""
    eigen = {}
    for basis, folge in _sprache(sprache)[1]:
        for i, z in enumerate(folge, 1):
            eigen[z] = ord(basis) + i / (len(folge) + 1)
    aus: list = []
    for z in text.casefold():
        if z in eigen:
            aus.append(eigen[z])
        else:
            aus.extend(ord(c) for c in unicodedata.normalize("NFKD", z) if not unicodedata.combining(c))
    return tuple(aus)


def index_zeile(text: str, angabe: str, rechts: bool) -> tuple[str, str]:
    """(Text links, Seitenangabe rechts) einer Zeile: rechtsbündig steht die Angabe für sich, sonst mit Komma hinter dem Eintrag."""
    if rechts or not angabe:
        return text, angabe
    return text + TRENNER_SEITE + angabe, ""


def _als_text(stuecke) -> str:
    """Die Seitenangabe (Stücke aus Text, fett, kursiv) als Text."""
    return "".join(t for t, _f, _k in stuecke)


def _fortlaufend(zeilen: list) -> list:
    """Untereinträge hinter ihren Haupteintrag in dieselbe Zeile: „Haupt, 2: Unter, 4; Unter, 5“."""
    aus: list = []
    for ebene, text, angabe in zeilen:
        teil = index_zeile(text, _als_text(angabe), False)[0]
        if ebene == 1 or not aus:
            aus.append([teil, []])
        else:
            aus[-1][1].append(teil)
    return [(1, haupt + (TRENNER_HAUPT + TRENNER_UNTER.join(unter) if unter else ""), []) for haupt, unter in aus]


def index_zeilen_bilden(eintraege, seiten, marken, opt: dict | None = None) -> list:
    """Zeilen des Stichwortverzeichnisses aus Einträgen und Seitenzahlen bilden: (Ebene, Text, Seitenangabe als Stücke). Ohne Seitenzahl
    steht der Querverweis „Siehe …“ (im Wort der Sprache) hinter dem Eintrag, sonst nach den Seitenzahlen. ``opt``: Sprache und Typ."""
    o = {**INDEX_VORGABE, **(opt or {})}
    wort = _sprache(o["sprache"])[0]
    baum: dict[tuple, dict] = {}
    for e, _p in eintraege:
        s = next(seiten)
        if e.marke in marken:
            a, z = next(seiten), next(seiten)
            s = (a, z) if z > a else a
        haupt, unter = e.sortierung()
        h = baum.setdefault((sortierschluessel(haupt, o["sprache"]), e.haupt), {"text": e.haupt, "seiten": {}, "siehe": [], "unter": {}})
        ziel = h if not e.unter else h["unter"].setdefault((sortierschluessel(unter, o["sprache"]), e.unter),
                                                           {"text": e.unter, "seiten": {}, "siehe": []})
        if e.siehe:
            if e.siehe not in ziel["siehe"]:
                ziel["siehe"].append(e.siehe)
        else:
            fk = ziel["seiten"].setdefault(s, [False, False])
            fk[0] |= e.fett; fk[1] |= e.kursiv

    def zeile(ebene: int, knoten) -> tuple:
        """Eine Zeile: Text (ohne Seitenzahl mit dem Querverweis) und die Seitenangaben als Stücke."""
        stuecke = []
        for s in sorted(knoten["seiten"], key=lambda x: x if isinstance(x, tuple) else (x, x)):
            if stuecke:
                stuecke.append((TRENNER_SEITE, False, False))
            text = f"{s[0]}–{s[1]}" if isinstance(s, tuple) else str(s)
            stuecke.append((text, *knoten["seiten"][s]))
        siehe = [f"{wort} {x}" for x in knoten["siehe"]]
        if not stuecke:
            return ebene, TRENNER_SIEHE.join([knoten["text"]] + siehe), []
        for x in siehe:
            stuecke.append((TRENNER_SIEHE + x, False, True))
        return ebene, knoten["text"], stuecke

    out = []
    for k in sorted(baum):
        h = baum[k]
        out.append(zeile(1, h))
        for u in sorted(h["unter"]):
            out.append(zeile(2, h["unter"][u]))
    return _fortlaufend(out) if o["typ"] == "fortlaufend" else out
