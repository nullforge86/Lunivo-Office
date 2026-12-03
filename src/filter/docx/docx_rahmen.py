"""DOCX: Absatzrahmen und Seitenrahmen zwischen XML und Dokumentmodell (ohne Qt)."""
from __future__ import annotations

from filter.docx.docx_erhalt import Beziehung, W, W_NS, als_text, hat_beziehung
from core.layout.drucklayout.ausgabe.objekte import STILE, rahmen_aus_text
from core.layout.drucklayout.ausgabe.seite import abstaende_pt
from lxml import etree


_VON_DOCX = {v[2]: k for k, v in STILE.items()}
_NACH_DOCX = {k: v[2] for k, v in STILE.items()}


_RAHMEN_SEITEN = (("top", "t"), ("bottom", "b"), ("left", "l"), ("right", "r"))


def absatzrahmen_aus_xml(bdr) -> str | None:
    """``w:pBdr`` → Rahmenangabe des Absatzes („Farbe|Breite pt|Art|Seiten|oben,unten,links,rechts“). ``None``, wenn nichts sichtbar ist oder die Seiten verschiedene
    Linien haben (dann bleibt das Element als erhaltene Eigenschaft im Absatz)."""
    if bdr is None:
        return None
    da = []
    for name, kurz in _RAHMEN_SEITEN:
        e = bdr.find(W + name)
        if e is not None and e.get(W + "val", "nil") not in ("nil", "none"):
            da.append((kurz, e))
    if not da or any(_name(k) in ("between", "bar") for k in bdr):
        return None
    erste = da[0][1]
    merkmale = {(e.get(W + "val"), e.get(W + "sz"), e.get(W + "color")) for _k, e in da}
    if len(merkmale) != 1:
        return None
    farbe = (erste.get(W + "color") or "000000").lower()
    farbe = "#" + ("000000" if farbe == "auto" else farbe)
    try:
        breite = int(erste.get(W + "sz") or 8) / 8.0
    except ValueError:
        breite = 1.0
    art = _VON_DOCX.get(erste.get(W + "val") or "", "einfach")
    abst = {k: e.get(W + "space") for k, e in da}
    abstand = ",".join(str(int(abst.get(k) or 4)) for k in "tblr") if any(v not in (None, "4") for v in abst.values()) else ""
    return f"{farbe}|{breite:g}|{art}|{''.join(k for k, _e in da)}|{abstand}"


def absatzrahmen_zu_xml(text: str):
    """Rahmenangabe des Absatzes → ``w:pBdr``; ``None``, wenn die Angabe nicht lesbar ist."""
    a = rahmen_aus_text(text)
    if a is None:
        return None
    farbe, breite, art, seiten, abstand = a
    bdr = etree.Element(W + "pBdr", nsmap={"w": W_NS})
    for name, kurz in _RAHMEN_SEITEN:
        if kurz not in seiten:
            continue
        e = etree.SubElement(bdr, W + name)
        e.set(W + "val", _NACH_DOCX.get(art, "single"))
        e.set(W + "sz", str(max(2, int(round(breite * 8)))))
        e.set(W + "space", str(int(round(abstand[("top", "bottom", "left", "right").index(name)] if abstand else 4))))
        e.set(W + "color", farbe.lstrip("#").upper() or "000000")
    return bdr if len(bdr) else None


def _name(e) -> str:
    return etree.QName(e).localname


def seitenrahmen_aus_xml(pb, einstellungen) -> dict | None:
    """``w:pgBorders`` (und die Angaben dazu in ``settings.xml``) → ``PageSettings.border``. Haben die Seiten verschiedene Linien, steht das Element zusätzlich als ``docx_roh`` im
    Rahmen (der Schreiber nimmt dann das Original)."""
    if pb is None:
        return None
    da = [(kurz, pb.find(W + name)) for name, kurz in (("top", "t"), ("bottom", "b"), ("left", "l"), ("right", "r"))]
    da = [(k, e) for k, e in da if e is not None and e.get(W + "val", "nil") not in ("nil", "none")]
    if not da:
        return None
    if any(hat_beziehung(e) for _k, e in da):
        raise Beziehung("pgBorders")
    e = da[0][1]
    farbe = (e.get(W + "color") or "000000").lower()
    try:
        breite = int(e.get(W + "sz") or 8) / 8.0
        raum = int(e.get(W + "space") or 24)
    except ValueError:
        breite, raum = 1.0, 24
    border = {"seiten": "".join(k for k, _e in da) or "tblr", "farbe": "#" + ("000000" if farbe == "auto" else farbe), "breite_pt": breite,
              "art": _VON_DOCX.get(e.get(W + "val") or "", "einfach"), "abstand_mm": raum / 72 * 25.4}
    if e.get(W + "val") in ("stars", "hearts", "triangles", "gems", "zigZag"):
        border["kunst"] = e.get(W + "val")
    if pb.get(W + "offsetFrom") == "text":
        border["messen"] = "text"
    border["abstand"] = ",".join(str(int((pb.find(W + n).get(W + "space") if pb.find(W + n) is not None else None) or 0)) for n in ("top", "bottom", "left", "right"))
    border["vordergrund"] = pb.get(W + "zOrder", "front") != "back"
    if einstellungen is not None:
        border["kopf"] = einstellungen.find(W + "bordersDoNotSurroundHeader") is None
        border["fuss"] = einstellungen.find(W + "bordersDoNotSurroundFooter") is None
        border["ausrichten"] = einstellungen.find(W + "alignBordersAndEdges") is not None
    if len({(k2.get(W + "val"), k2.get(W + "sz"), k2.get(W + "color")) for _k, k2 in da}) > 1:
        border["docx_roh"] = als_text(pb)
    return border


def seitenrahmen_zu_xml(b: dict):
    """``PageSettings.border`` → ``w:pgBorders``."""
    if b.get("docx_roh"):
        from docx.oxml import parse_xml
        return parse_xml(b["docx_roh"])
    pb = etree.Element(W + "pgBorders", nsmap={"w": W_NS})
    pb.set(W + "offsetFrom", "text" if b.get("messen") == "text" else "page")
    pb.set(W + "zOrder", "front" if b.get("vordergrund", True) else "back")
    ab = dict(zip(("top", "bottom", "left", "right"), abstaende_pt(b)))
    for name, kurz in (("top", "t"), ("left", "l"), ("bottom", "b"), ("right", "r")):
        if kurz not in b.get("seiten", "tblr"):
            continue
        e = etree.SubElement(pb, W + name)
        e.set(W + "val", b.get("kunst") or _NACH_DOCX.get(b.get("art", "einfach"), "single"))
        e.set(W + "sz", str(max(2, int(round(float(b.get("breite_pt", 1.0)) * 8)))))
        e.set(W + "space", str(min(31, int(round(ab[name])))))
        e.set(W + "color", (b.get("farbe") or "#000000").lstrip("#").upper())
    return pb if len(pb) else None


def seitenrahmen_einstellungen(b: dict) -> dict:
    """Welche Elemente in ``settings.xml`` zum Seitenrahmen gehören: Name → an/aus."""
    return {"bordersDoNotSurroundHeader": not b.get("kopf", True), "bordersDoNotSurroundFooter": not b.get("fuss", True), "alignBordersAndEdges": bool(b.get("ausrichten"))}
