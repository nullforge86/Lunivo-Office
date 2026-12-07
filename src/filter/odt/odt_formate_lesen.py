"""ODT lesen: Zeichen- und Absatzeigenschaften eines Stils in die Formate des Dokumentmodells umsetzen. Gebraucht vom Dokumentleser und von den Formen."""
from __future__ import annotations

from filter.odt.odt_modell_leser import _farbe
from filter.odt.odt_xml import _pt, _px

_AUSRICHTUNG = {"center": "mitte", "end": "rechts", "right": "rechts", "justify": "block"}


def _zeichen(p: dict, stile) -> dict:
    """Zeichenformat aus den Stileigenschaften."""
    f: dict = {}
    familie = stile.schriften.get(p.get("style:font-name", ""), "") or p.get("fo:font-family", "").strip("'\"")
    if familie:
        f["schrift"] = familie
    groesse = _pt(p.get("fo:font-size"))
    if groesse:
        f["groesse_pt"] = groesse
    if p.get("fo:font-weight") in {"bold", "600", "700", "800", "900"}:
        f["fett"] = True
    if p.get("fo:font-style") in ("italic", "oblique"):
        f["kursiv"] = True
    if p.get("style:text-underline-style") not in (None, "none"):
        f["unterstrichen"] = True
    if p.get("style:text-line-through-style") not in (None, "none"):
        f["durchgestrichen"] = True
    for quelle, name in (("fo:color", "farbe"), ("fo:background-color", "marker")):
        if _farbe(p.get(quelle)):
            f[name] = p[quelle]
    lage = p.get("style:text-position", "").split()
    if lage and lage[0] in ("super", "sub"):
        f["hoch_tief"] = "hoch" if lage[0] == "super" else "tief"
    return f


def _absatz(p: dict) -> dict:
    """Absatzformat aus den Stileigenschaften."""
    f: dict = {}
    if p.get("fo:text-align") in _AUSRICHTUNG:
        f["ausrichtung"] = _AUSRICHTUNG[p["fo:text-align"]]
    for quelle, name in (("fo:margin-left", "einzug_links"), ("fo:margin-right", "einzug_rechts"), ("fo:margin-top", "abstand_vor"),
                         ("fo:margin-bottom", "abstand_nach"), ("fo:text-indent", "einzug_erste")):
        if quelle in p and not p[quelle].endswith("%") and _px(p[quelle]):
            f[name] = _px(p[quelle])
    if p.get("fo:break-before") == "page":
        f["seitenumbruch_vor"] = True
    return f
