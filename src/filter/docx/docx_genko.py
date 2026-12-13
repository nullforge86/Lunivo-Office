"""Genko (Seitenlayout ▸ Genko-Einstellung) in DOCX.

Das Raster des Abschnitts steht als ``w:docGrid`` (``snapToChars``) im ``w:sectPr``: Word und WPS setzen damit ebenso viele Zeichen je Zeile und
Zeilen je Seite. Die genauen Angaben (Rasterart, Linienfarbe, Umbruchregeln) stehen als Dokumentvariable ``LunivoGenko<Abschnitt>`` in
``settings.xml`` — wie die erlaubten Vorlagen des Dokumentschutzes (``docx_schutz.py``); nur mit ihr wird ``w:docGrid`` beim Lesen zu Genko,
ein fremdes Dokumentraster bleibt unverändert erhalten."""
from __future__ import annotations

import json

from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from lxml import etree

from core.dokument.abschnitte import PageSettings
from filter.docx.docx_schreiber_hilfen import PT_JE_PX, TWIP_JE_PX, _SETTINGS_DANACH

VARIABLE = "LunivoGenko"
CHARSPACE_JE_PT = 4096              # ``w:charSpace`` zählt in 1/4096 Punkt über der Standardschriftgröße
STANDARD_HALBPUNKTE = 20            # Schriftgröße ohne Angabe in ``w:docDefaults``: 10 pt (ECMA-376)
ARTEN = ("raster", "unterstreichen", "rahmen")


def _name(nummer: int) -> str:
    """Name der Dokumentvariablen des Abschnitts ``nummer`` (ab 0)."""
    return f"{VARIABLE}{nummer}"


def _grundgroesse_pt(stile) -> float:
    """Die Standardschriftgröße des Dokuments (``w:docDefaults``) in Punkt; auf sie bezieht sich ``w:charSpace``."""
    sz = stile.find(f"{qn('w:docDefaults')}/{qn('w:rPrDefault')}/{qn('w:rPr')}/{qn('w:sz')}")
    wert = sz.get(qn("w:val")) if sz is not None else None
    return (int(wert) if wert and wert.isdigit() else STANDARD_HALBPUNKTE) / 2


def schreiben(sectpr, p: PageSettings, nummer: int, einstellungen, stile) -> None:
    """Das Genko des Abschnitts ``nummer`` schreiben: ``w:docGrid`` in ``sectpr`` (ein erhaltenes fremdes Raster weicht) und die Angaben als
    Dokumentvariable in ``einstellungen`` (``w:settings``). ``stile``: ``w:styles`` mit der Standardschriftgröße. Ohne Genko nichts."""
    for v in list(einstellungen.iter(qn("w:docVar"))):
        if v.get(qn("w:name")) == _name(nummer):
            v.getparent().remove(v)
    raster = p.genko_raster_px()
    if raster is None:
        return
    for alt in sectpr.findall(qn("w:docGrid")):
        sectpr.remove(alt)
    zelle, zeile = raster
    g = OxmlElement("w:docGrid")
    g.set(qn("w:type"), "snapToChars")
    g.set(qn("w:linePitch"), str(round(zeile * TWIP_JE_PX)))
    g.set(qn("w:charSpace"), str(round((zelle * PT_JE_PX - _grundgroesse_pt(stile)) * CHARSPACE_JE_PT)))
    sectpr.append(g)
    variablen = einstellungen.find(qn("w:docVars"))
    if variablen is None:
        variablen = OxmlElement("w:docVars")
        einstellungen.insert_element_before(variablen, *_SETTINGS_DANACH[2:])
    v = OxmlElement("w:docVar")
    v.set(qn("w:name"), _name(nummer)); v.set(qn("w:val"), json.dumps(p.genko, ensure_ascii=False))
    variablen.append(v)


def lesen(einstellungen, nummer: int) -> dict | None:
    """Das Genko des Abschnitts ``nummer`` aus der Dokumentvariablen; ``None``, wenn die Datei keines (oder kein lesbares) hat."""
    for v in einstellungen.iter(qn("w:docVar")):
        if v.get(qn("w:name")) != _name(nummer):
            continue
        try:
            g = json.loads(v.get(qn("w:val")) or "")
            zeilen, zeichen = int(g["zeilen"]), int(g["zeichen"])
        except (ValueError, TypeError, KeyError):
            return None
        if zeilen < 1 or zeichen < 1 or not isinstance(g, dict):
            return None
        farbe = g.get("farbe") if isinstance(g.get("farbe"), str) else ""
        return {"zeilen": zeilen, "zeichen": zeichen, "art": g.get("art") if g.get("art") in ARTEN else ARTEN[0], "farbe": farbe,
                "asiat": bool(g.get("asiat", False)), "haengend": bool(g.get("haengend", True))}
    return None


def ohne_raster(roh: list) -> list:
    """Die erhaltenen Eigenschaften des Abschnitts ohne ``w:docGrid`` (das schreibt bei Genko ``schreiben``)."""
    return [r for r in roh if etree.QName(etree.fromstring(r)).localname != "docGrid"]
