"""Verzeichnisse: Inhalt, Abbildungen, Tabellen, Stichwörter, Literatur.

Ein Verzeichnis besteht im Dokumentmodell aus einem Kopfabsatz (Format ``toc: kopf``, ``verzeichnis_art``, beim Inhaltsverzeichnis ``toc_opt``) und je Eintrag
einem Absatz (``toc: zeileN``) mit rechtem Tabstopp und der Seitenzahl hinter dem Text (``verzeichnis_setzen`` der Bearbeitungssitzung). „Verzeichnisse
aktualisieren“ findet sie daran wieder. In DOCX tragen sie die Formatvorlagen „TOC Heading“, „TOC 1–3“, „Table of Figures“, „Index 1“ und „Bibliography“.

Das Inhaltsverzeichnis merkt sich am Kopf seine Einstellungen (``toc_opt``, Fenster „Inhaltsverzeichnis“): Füllzeichen, Ebenen 1–9, Seitenzahlen anzeigen,
rechtsbündig, Verknüpfungen. Mit Verknüpfungen bekommt jede Überschrift eine verborgene Textmarke „_Toc…“, die Zeile verweist darauf (Strg+Klick springt hin).
Dazu „Inhaltsverzeichnis bilden aus“ (Fenster „Optionen für Inhaltsverzeichnis“): Formatvorlagen (``vorlagen``: leer = jede Vorlage mit ihrer
Gliederungsebene, sonst JSON Name → Ebene), Gliederungsebenen des Absatzes und Verzeichniseintragsfelder (TC "Text" \\l Ebene).

Das Stichwortverzeichnis merkt sich am Kopf ebenfalls seine Einstellungen (``toc_opt`` als JSON, Seitenleiste „Index“): Typ (eingezogen oder fortlaufend),
Spalten, Sprache (Sortierung, Wort des Querverweises), Seitenzahlen rechtsbündig und Füllzeichen. Mit mehr als einer Spalte steht es in einem eigenen
fortlaufenden Abschnitt mit dieser Spaltenzahl.
"""
from __future__ import annotations

import json
import re

from core.dokument import Abschnitt, Auswahl, Position
from core.formatvorlagen import vorlagenkette
from core.geometrie import mm_to_px
from core.dokument.modell import offset_zu_position, position_zu_offset
from core.referenzen.querverweise import Eintrag, aus_text, lesezeichen_liste
from core.verzeichnisse.inhaltsverzeichnis.verzeichnis_kern import (INDEX_SPALTEN, INDEX_SPRACHEN, INDEX_TYPEN, INDEX_VORGABE, index_zeile,
    index_zeilen_bilden)
from core.referenzen.literaturverzeichnis import literaturverzeichnis

TOC_VORGABE = {"fuell": "punkt", "ebenen": 3, "seitenzahlen": True, "rechts": True, "links": True,
               "aus_vorlagen": True, "aus_gliederung": True, "aus_feldern": False, "vorlagen": ""}
TOC_EBENEN = (1, 9)                     # kleinste und größte Gliederungsebene eines Inhaltsverzeichnisses
_SCHALTER = ("seitenzahlen", "rechts", "links", "aus_vorlagen", "aus_gliederung", "aus_feldern")
_TC = re.compile(r'^\s*TC\s+"([^"]*)"(.*)$', re.IGNORECASE)            # Verzeichniseintragsfeld: TC "Text" \l Ebene \f Art
_TC_EBENE = re.compile(r'\\l\s+"?(\d)', re.IGNORECASE)
_TC_ART = re.compile(r'\\f\s+"?(\w)', re.IGNORECASE)
TOC_FUELL = ("", "punkt", "strich", "linie")           # Auswahl im Fenster (Schlüssel aus core/formatierung/absatz/tabfuell.py)

ARTEN = {
    "toc": "Inhaltsverzeichnis",
    "abb": "Abbildungsverzeichnis",
    "tab": "Tabellenverzeichnis",
    "index": "Stichwortverzeichnis",
    "lit": "Literaturverzeichnis",
}


def toc_opt_text(opt: dict) -> str:
    """Optionen des Inhaltsverzeichnisses als Text für die Speicherung; die Zuordnung der Formatvorlagen steht zuletzt (sie darf „|“ enthalten)."""
    o = {**TOC_VORGABE, **opt}
    return "|".join([str(o["fuell"]), str(int(o["ebenen"]))] + [str(int(bool(o[s]))) for s in _SCHALTER] + [str(o["vorlagen"] or "")])


def toc_opt_lesen(text: str | None) -> dict:
    """Optionen des Inhaltsverzeichnisses aus dem Text (auch der ältere mit fünf Angaben); Fehlendes aus der Vorgabe."""
    o = dict(TOC_VORGABE)
    teile = (text or "").split("|", len(_SCHALTER) + 2)
    if len(teile) in (5, len(_SCHALTER) + 3):
        try:
            o.update(fuell=teile[0] if teile[0] in TOC_FUELL else "", ebenen=max(TOC_EBENEN[0], min(TOC_EBENEN[1], int(teile[1]))))
        except ValueError:
            return o
        o.update({s: w == "1" for s, w in zip(_SCHALTER, teile[2:])})
        if len(teile) > 5:
            o["vorlagen"] = teile[-1] if _zuordnung(teile[-1]) is not None else ""
    return o


def _zuordnung(text: str) -> dict | None:
    """Die eigene Zuordnung Formatvorlage → Ebene (``vorlagen`` als JSON); None: Vorgabe, jede Vorlage mit ihrer Gliederungsebene."""
    if not text:
        return None
    try:
        d = json.loads(text)
        return {str(n): int(e) for n, e in d.items() if 1 <= int(e) <= 9}
    except (ValueError, TypeError, AttributeError):
        return None


def toc_vorlagen(dok) -> list[tuple[str, int]]:
    """Die Absatzvorlagen des Dokuments mit ihrer Gliederungsebene (0: keine): zuerst die Überschriften nach Ebene, dann die übrigen nach Namen."""
    aus = [(n, int(v.ebene or 0)) for n, v in dok.vorlagen.items() if v.art == "absatz"]
    return sorted(aus, key=lambda x: (x[1] == 0, x[1], x[0].casefold()))


def _koepfe(dok) -> list:
    """Die Kopfabsätze aller Verzeichnisse in Dokumentreihenfolge."""
    return [a for a in dok.absaetze() if a.format.get("toc") == "kopf" and a.format.get("verzeichnis_art")]


def index_optionen_pruefen(opt: dict | None) -> dict:
    """Einstellungen des Stichwortverzeichnisses: bekannte Angaben mit gültigen Werten, Fehlendes und Ungültiges aus der Vorgabe."""
    o = {**INDEX_VORGABE, **{s: w for s, w in (opt or {}).items() if s in INDEX_VORGABE}}
    v = INDEX_VORGABE
    try:
        spalten = int(o["spalten"])
    except (TypeError, ValueError):
        spalten = v["spalten"]
    return {"typ": o["typ"] if o["typ"] in INDEX_TYPEN else v["typ"], "spalten": max(INDEX_SPALTEN[0], min(INDEX_SPALTEN[1], spalten)),
            "sprache": o["sprache"] if o["sprache"] in INDEX_SPRACHEN else v["sprache"], "rechts": bool(o["rechts"]),
            "fuell": o["fuell"] if o["fuell"] in TOC_FUELL else v["fuell"]}


def index_opt_text(opt: dict | None) -> str:
    """Einstellungen des Stichwortverzeichnisses als Text für den Kopf."""
    return json.dumps(index_optionen_pruefen(opt), ensure_ascii=False, sort_keys=True)


def index_opt_lesen(text: str | None) -> dict:
    """Einstellungen des Stichwortverzeichnisses aus dem Text am Kopf; Fehlendes aus der Vorgabe."""
    try:
        d = json.loads(text or "{}")
    except ValueError:
        d = {}
    return index_optionen_pruefen(d if isinstance(d, dict) else {})


def index_optionen(doc) -> dict:
    """Einstellungen des ersten Stichwortverzeichnisses im Dokument (ohne eines: die Vorgabe)."""
    for a in _koepfe(doc):
        if a.format.get("verzeichnis_art") == "index":
            return index_opt_lesen(a.format.get("toc_opt"))
    return dict(INDEX_VORGABE)


def index_beispiel(beispiele, opt: dict | None) -> list[tuple[int, str, str]]:
    """Zeilen eines Stichwortverzeichnisses aus Beispielen (Haupteintrag, Untereintrag, Seite, Querverweis) mit diesen Einstellungen:
    (Ebene, Text, Seitenangabe rechts) wie im Dokument (Seitenansicht der Seitenleiste)."""
    o = index_optionen_pruefen(opt)
    eintraege = [(Eintrag(haupt, unter, siehe=siehe), seite) for haupt, unter, seite, siehe in beispiele]
    zeilen = index_zeilen_bilden(eintraege, iter([seite for _e, seite in eintraege]), {}, o)
    rechts = _index_rechts(o)
    return [(ebene, *index_zeile(text, _seite_text(angabe), rechts)) for ebene, text, angabe in zeilen]


def toc_beispiel(beispiele, opt: dict | None) -> list[tuple[int, str, str]]:
    """Zeilen eines Inhaltsverzeichnisses aus Beispielen (Ebene, Text, Seite) mit diesen Einstellungen: (Ebene, Text, Seitenangabe rechts) wie im
    Dokument — nur die Ebenen bis „Ebenen anzeigen“, ohne rechtsbündige Seitenzahl steht sie hinter dem Text (Seitenansicht des Fensters)."""
    o = {**TOC_VORGABE, **(opt or {})}
    aus = []
    for ebene, text, seite in beispiele:
        if not TOC_EBENEN[0] <= int(ebene) <= int(o["ebenen"]):
            continue
        angabe = _seite_text(seite) if o["seitenzahlen"] else ""
        rechts = bool(angabe) and o["rechts"]
        aus.append((int(ebene), text + (" " + angabe if angabe and not rechts else ""), angabe if rechts else ""))
    return aus


def _index_rechts(o: dict) -> bool:
    """Stehen die Seitenzahlen rechtsbündig? Fortlaufend nie (die Untereinträge folgen in derselben Zeile)."""
    return o["rechts"] and o["typ"] == INDEX_TYPEN[0]


def toc_optionen(doc) -> dict | None:
    """Einstellungen des ersten Inhaltsverzeichnisses im Dokument (None, wenn es keines gibt)."""
    for a in _koepfe(doc):
        if a.format.get("verzeichnis_art") == "toc":
            return toc_opt_lesen(a.format.get("toc_opt"))
    return None


def vorhanden(doc, art: str) -> bool:
    """Wahr, wenn das Dokument ein Verzeichnis dieser Art enthält."""
    return any(a.format.get("verzeichnis_art") == art for a in _koepfe(doc))


def _stellen(dok) -> dict:
    """Absatz-Id → Stelle des Absatzanfangs im Rohtext."""
    aus, n = {}, 0
    for a in dok.absaetze():
        aus[a.id] = n
        n += a.laenge + 1
    return aus


def _toc_ebene(dok, a, o: dict, zuordnung: dict | None) -> int:
    """Ebene des Absatzes im Inhaltsverzeichnis laut „Inhaltsverzeichnis bilden aus“ (0: kommt nicht hinein). Die Gliederungsebene
    des Absatzes geht der Formatvorlage vor."""
    if o["aus_gliederung"] and a.format.get("gliederungsebene"):
        return int(a.format["gliederungsebene"])
    if not o["aus_vorlagen"]:
        return 0
    if zuordnung is not None:
        return zuordnung.get(a.format.get("vorlage", ""), 0)
    kette = vorlagenkette(dok, a.format.get("vorlage", ""))
    return kette[-1].ebene if kette else 0


def _tc_eintraege(k, ebenen: int):
    """(Ebene, Text, Absatz-Id, Stelle) der Verzeichniseintragsfelder (ohne \\f oder mit \\f C) außerhalb von Verzeichnissen."""
    s = k.sitzung
    for auswahl, anweisung, _text in s.felder():
        m = _TC.match(anweisung)
        if not m:
            continue
        art, e = _TC_ART.search(m.group(2)), _TC_EBENE.search(m.group(2))
        lvl, aid = int(e.group(1)) if e else 1, auswahl.anker.absatz_id
        if (not art or art.group(1).upper() == "C") and 1 <= lvl <= ebenen and m.group(1).strip() and s._absatz(aid).format.get("toc") is None:
            yield lvl, m.group(1).strip(), aid, position_zu_offset(s.dokument, auswahl.anker)


def _ueberschriften(k, o: dict) -> list:
    """(Ebene, Text, Absatz-Id, Stelle) der Einträge laut „Inhaltsverzeichnis bilden aus“ außerhalb von Verzeichnissen, in Dokumentreihenfolge."""
    dok = k.sitzung.dokument
    ebenen, zuordnung, stellen = int(o["ebenen"]), _zuordnung(o["vorlagen"]), _stellen(dok)
    aus = []
    for a in dok.absaetze():
        lvl = _toc_ebene(dok, a, o, zuordnung)
        if 1 <= lvl <= ebenen and a.text().strip() and a.format.get("toc") is None:
            aus.append((lvl, a.text().strip(), a.id, stellen[a.id]))
    if o["aus_feldern"]:
        aus = sorted(aus + list(_tc_eintraege(k, ebenen)), key=lambda e: e[3])
    return aus


def _beschriftungen(dok, label: str):
    """Beschriftungen mit dem Label (zum Beispiel Abbildung) samt Stellen."""
    stellen = _stellen(dok)
    for a in dok.absaetze():
        if a.format.get("beschriftung") == label and a.text().strip():
            yield 1, a.text().strip(), a.id, stellen[a.id]


def _toc_marken(k, ueberschriften: list) -> dict:
    """Absatz-Id → Name der verborgenen Textmarke „_Toc…“ an der Überschrift; fehlende werden gesetzt (in einem Schritt mit dem Verzeichnis)."""
    s = k.sitzung
    marken = s.textmarken()
    vorhanden_ = {n for n in marken}
    aus = {}
    for n, a in marken.items():
        if n.startswith("_Toc"):
            aus.setdefault(a.anker.absatz_id, n)
    zaehler = 1
    for _l, _t, aid, _p in ueberschriften:
        if aid in aus:
            continue
        while f"_Toc{zaehler:06d}" in vorhanden_:
            zaehler += 1
        name = f"_Toc{zaehler:06d}"
        vorhanden_.add(name)
        s.textmarke_setzen(name, Auswahl(Position(aid, 0), Position(aid, max(1, s._absatz(aid).laenge))))
        aus[aid] = name
    return aus


def _stichwoerter(k):
    """[(Eintrag, Stelle)] aus den markierten Textstellen (eine Stelle je zusammenhängender Markierung)."""
    dok = k.sitzung.dokument
    aus = []
    for fund in k.sitzung.bereiche(lambda f: "index" in f, lambda f: (f["index"], f.get("index_opt", ""))):
        a = k.sitzung._absatz(fund.anker.absatz_id)
        versatz, schl = 0, None
        for x in a.inhalte:
            n = len(x.text) if hasattr(x, "text") else 1
            if versatz == fund.anker.versatz:
                schl = (x.format.get("index", ""), x.format.get("index_opt", ""))
            versatz += n
        if schl:
            aus.append((aus_text(*schl), position_zu_offset(dok, fund.anker)))
    return aus


def _index_zeilen(k, opt: dict | None = None) -> list:
    """Zeilen des Stichwortverzeichnisses: Haupteinträge, darunter eingerückt (oder fortlaufend dahinter) die Untereinträge; „Siehe …“ statt
    Seitenzahl, Seitenbereiche aus Textmarken, fette/kursive Seitenzahlen als Stücke (Text, fett, kursiv); sortiert nach der Sprache in ``opt``."""
    eintraege = _stichwoerter(k)
    marken = {d["name"]: d for d in lesezeichen_liste(k)}
    pos = []
    for e, p in eintraege:
        pos.append(p)
        if e.marke in marken:
            pos += [marken[e.marke]["von"], max(marken[e.marke]["von"], marken[e.marke]["bis"] - 1)]
    seiten = iter(k.seiten_von(pos)) if pos else iter(())
    return index_zeilen_bilden(eintraege, seiten, marken, index_optionen_pruefen(opt))


def zeilen_fuer(k, art: str, opt: dict | None = None) -> list[tuple]:
    """→ [(Ebene, Text, Seitenangabe)]; beim Inhaltsverzeichnis mit Verknüpfungen (``opt["links"]``) als viertes die Textmarke.
    Die Seitenangabe ist Text oder eine Liste von Stücken (Text, fett, kursiv)."""
    dok = k.sitzung.dokument
    if art == "toc":
        o = {**TOC_VORGABE, **(opt or {})}
        ue = _ueberschriften(k, o)
        s = k.seiten_von([p for _l, _t, _i, p in ue]) if ue else []
        if o["links"]:
            marken = _toc_marken(k, ue)
            return [(l, t, n, marken[aid]) for (l, t, aid, _p), n in zip(ue, s)]
        return [(l, t, n) for (l, t, _i, _p), n in zip(ue, s)]
    if art in ("abb", "tab"):
        ue = list(_beschriftungen(dok, "Abbildung" if art == "abb" else "Tabelle"))
        s = k.seiten_von([p for _l, _t, _i, p in ue]) if ue else []
        return [(l, t, n) for (l, t, _i, _p), n in zip(ue, s)]
    if art == "index":
        return _index_zeilen(k, opt)
    if art == "lit":
        return [(1, z, "") for z in literaturverzeichnis(k.quellen, k.zitierweise)]
    return []


def _seite_text(seite) -> str:
    """Die Seitenangabe als Text: ein Text oder Stücke (Text, fett, kursiv), wie sie das Stichwortverzeichnis liefert."""
    return seite if isinstance(seite, str) else "".join(t for t, _f, _k in seite)


def _index_spalten(s, ids: list, spalten: int) -> None:
    """Das Stichwortverzeichnis (Kopf und Zeilen ``ids``) in einen eigenen fortlaufenden Abschnitt mit ``spalten`` Textspalten legen. Steht es schon
    allein in einem Abschnitt (dahinter höchstens leere Absätze), bekommt dieser die Spaltenzahl; einspaltig bleibt ein Verzeichnis ohne eigenen
    Abschnitt, wo es ist. In einer Tabelle oder einem Rahmen gibt es keine Spalten."""
    besitzer, bloecke, i, _a = s.dokument.finde(ids[0])
    if not isinstance(besitzer, Abschnitt):
        return
    nr = s.dokument.abschnitte.index(besitzer)
    ende = i + len(ids)
    danach = bloecke[ende:]
    leer_danach = all(getattr(b, "laenge", 1) == 0 and not getattr(b, "format", {}) for b in danach)
    if i == 0 and leer_danach:
        if besitzer.seite.spalten != spalten:
            s.seite_setzen(nr, spalten=spalten)
        return
    if spalten == INDEX_SPALTEN[0]:
        return
    if danach:
        s.abschnitt_vor_einfuegen(danach[0].id, "fortlaufend", besitzer.seite)
    if i == 0:
        s.seite_setzen(nr, spalten=spalten)
    else:
        seite = besitzer.seite.copy()
        seite.spalten = spalten
        s.abschnitt_vor_einfuegen(ids[0], "fortlaufend", seite)


def _schreiben(k, s, art: str, zeilen: list, opt: dict | None) -> None:
    """Schreibt das Verzeichnis (ersetzt ein vorhandenes der Art) im Rahmen eines laufenden Schrittes."""
    io = index_optionen_pruefen(opt) if art == "index" else None
    if art == "toc":
        o = {**TOC_VORGABE, **(opt or {})}
    elif io is not None:
        o = {**TOC_VORGABE, "fuell": io["fuell"], "links": False, "rechts": _index_rechts(io)}
    else:
        o = {**TOC_VORGABE, "fuell": "", "links": False}
    seite_ = k.seite.copy()
    if io is not None:
        seite_.spalten = io["spalten"]
    breite = seite_.spalten_breite_px
    eintraege = []
    for lvl, text, seite, *marke in zeilen:
        angabe = _seite_text(seite) if o["seitenzahlen"] else ""
        if io is not None:
            text, angabe = index_zeile(text, angabe, o["rechts"])
        rechts = bool(angabe) and o["rechts"]
        eintraege.append((lvl, text + (("\t" if rechts else " ") + angabe if angabe else ""), marke[0] if marke and marke[0] else None, rechts))
    optionen = toc_opt_text(o) if art == "toc" else index_opt_text(io) if io is not None else ""
    ids = s.verzeichnis_setzen(art, ARTEN[art], [(l, t, "#" + m if m else "") for l, t, m, _r in eintraege], optionen=optionen)
    kopf = ids[0]
    s.zeichenformat_anwenden({"fett": True, "groesse_pt": 14.0}, Auswahl(Position(kopf, 0), Position(kopf, s._absatz(kopf).laenge)))
    s.absatzformat_anwenden({"abstand_nach": 6.0 / 0.75 * 0.75}, absatz_ids=[kopf])
    for aid, (lvl, _t, _m, rechts) in zip(ids[1:], eintraege):
        fmt = {}
        if art in ("toc", "index"):
            fmt["einzug_links"] = mm_to_px(6) * (lvl - 1) or None
        if rechts:
            fmt["tabstopps"] = [[float(breite), "rechts", ""]]
            if o["fuell"]:
                fmt["tabfuell"] = f"{round(float(breite), 2)}:{o['fuell']}"
        if fmt:
            s.absatzformat_anwenden(fmt, absatz_ids=[aid])
    if io is not None:
        _index_spalten(s, ids, io["spalten"])


def verzeichnis_einfuegen(k, art: str = "toc", opt: dict | None = None) -> int:
    """Verzeichnis an der Schreibmarke einfügen. Gibt es schon eines der Art, wird es mit ``opt`` neu geschrieben."""
    anzahl = [0]

    def f(s):
        """Verzeichnis als einen Schritt in das Dokument einfügen."""
        with s.gruppe("Verzeichnis"):
            zeilen = zeilen_fuer(k, art, opt)
            anzahl[0] = len(zeilen)
            if zeilen:
                _schreiben(k, s, art, zeilen, opt)
    k.aendern(f)
    if anzahl[0]:
        verzeichnis_aktualisieren(k)       # Seitenzahlen nach dem Einfügen (das Verzeichnis schiebt den Text)
    return anzahl[0]


def verzeichnis_aktualisieren(k, nur: str | None = None) -> int:
    """Alle Verzeichnisse (oder nur die der Art ``nur``) neu schreiben; gibt die Zahl der Zeilen zurück."""
    n = [0]

    def f(s):
        """Alle Verzeichnisse in einem Schritt neu aufbauen."""
        with s.gruppe("Verzeichnisse aktualisieren"):
            for kopf in list(_koepfe(s.dokument)):
                art = kopf.format["verzeichnis_art"]
                if nur and art != nur:
                    continue
                opt = (toc_opt_lesen(kopf.format.get("toc_opt")) if art == "toc"
                       else index_opt_lesen(kopf.format.get("toc_opt")) if art == "index" else None)
                zeilen = zeilen_fuer(k, art, opt)
                _schreiben(k, s, art, zeilen, opt)
                n[0] += len(zeilen)
    k.aendern(f)
    return n[0]
