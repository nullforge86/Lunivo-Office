"""DOCX-Leser, gemeinsame Werte und Hilfen: Namensräume, Zuordnungstabellen, das Zeichen für „nicht abbildbar“, kleine Lesehilfen für
XML-Attribute, die Formatvorlagen der Datei (``_Stile``) und die Umrechnung von ``w:rPr`` und ``w:pPr`` in die Formatangaben des Modells."""
from __future__ import annotations

import re

import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from filter.docx.docx_rahmen import absatzrahmen_aus_xml

PX_JE_TWIP = 1.0 / 15.0
_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_NS = {"w": _W[1:-1], "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing", "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
       "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
_R = "{" + _NS["r"] + "}"
_STIL_VORLAGE = {"heading1": "Überschrift 1", "heading2": "Überschrift 2", "heading3": "Überschrift 3", "heading4": "Überschrift 4", "heading5": "Überschrift 5",
                 "heading6": "Überschrift 6", "heading7": "Überschrift 7", "heading8": "Überschrift 8", "heading9": "Überschrift 9", "title": "Titel",
                 "subtitle": "Untertitel", "quote": "Zitat"}
_RPR_BEKANNT = {"rStyle", "rFonts", "sz", "szCs", "b", "bCs", "i", "iCs", "u", "strike", "dstrike", "caps", "smallCaps", "vertAlign", "color", "highlight", "shd", "lang",
                "noProof", "kern", "webHidden", "eastAsianLayout", "ins", "del"}
_PPR_BEKANNT = {"pStyle", "jc", "ind", "spacing", "pageBreakBefore", "shd", "numPr", "outlineLvl", "keepNext", "keepLines", "widowControl", "contextualSpacing", "rPr",
                "suppressAutoHyphens", "snapToGrid", "adjustRightInd", "autoSpaceDE", "autoSpaceDN", "wordWrap", "overflowPunct", "topLinePunct", "kinsoku", "tabs"}
_TAB_ART = {"left": 0, "start": 0, "num": 0, "right": 1, "end": 1, "center": 2, "decimal": 3}
_TAB_FUELL = {"dot": ".", "hyphen": "-", "underscore": "_", "middleDot": "·"}
_ABSCHNITT_ART = {"nextPage": "naechste", "continuous": "fortlaufend", "evenPage": "gerade", "oddPage": "ungerade"}
_HIGHLIGHT = {"yellow": "#ffff00", "green": "#00ff00", "cyan": "#00ffff", "magenta": "#ff00ff", "blue": "#0000ff", "red": "#ff0000", "darkBlue": "#000080",
              "darkCyan": "#008080", "darkGreen": "#008000", "darkMagenta": "#800080", "darkRed": "#800000", "darkYellow": "#808000", "darkGray": "#808080",
              "lightGray": "#c0c0c0", "black": "#000000", "white": "#ffffff"}
_ZAHLENART = {"decimal": "dezimal", "lowerLetter": "klein", "upperLetter": "gross", "lowerRoman": "roem_klein", "upperRoman": "roem_gross"}
# ``w:textDirection`` des Abschnitts (Übergangsnamen und die strengen Namen aus ECMA-376) → Textrichtung des Fließtexts
_TEXTRICHTUNG = {"lrTb": "waagerecht", "tb": "waagerecht", "tbRl": "senkrecht_rl", "rl": "senkrecht_rl", "tbLrV": "senkrecht_lr", "lrV": "senkrecht_lr",
                 "tbRlV": "dreh90", "rlV": "dreh90", "btLr": "dreh270", "lr": "dreh270", "lrTbV": "asiatisch270", "tbV": "asiatisch270"}
_PUNKT = {"•": "disc", "·": "disc", "◦": "circle", "o": "circle", "○": "circle", "▪": "square", "■": "square", "§": "square", "": "disc", "": "disc"}
_PLATZHALTER = "①②③④⑤⑥⑦⑧⑨"
_BILDER = {"png", "jpeg", "gif", "bmp", "tiff", "emf", "wmf", "svg", "webp"}


class _Nicht(Exception):
    """Etwas, das dieser Leser nicht abbildet: der Aufrufer nimmt den bisherigen Weg."""


def _name(e) -> str:
    """Lokaler Name des XML-Elements."""
    return e.tag.rsplit("}", 1)[-1] if isinstance(e.tag, str) else ""


def _val(e, attr: str = "val"):
    """Wert des Attributs im Word-Namensraum; ``None`` ohne Element."""
    return None if e is None else e.get(_W + attr)


def _an(e, attr: str = "val") -> bool:
    """Ein- und Ausschalter wie ``w:b``: vorhanden und nicht ausdrücklich aus."""
    return e is not None and e.get(_W + attr) not in ("0", "false", "off")


def _zahl(wert, standard=None):
    """Zahl aus dem Wert; bei Fehlern der Standard."""
    try:
        return float(wert)
    except (TypeError, ValueError):
        return standard


def _farbe(wert: str | None) -> str | None:
    """Farbe als ``#rrggbb``; ``None``, wenn ungültig."""
    return "#" + wert.lower() if wert and re.fullmatch(r"[0-9a-fA-F]{6}", wert) else None


class _Stile:
    """Docdefaults und Formatvorlagen (mit ``basedOn``-Kette) aus ``styles.xml``."""

    def __init__(self, wurzel):
        """Legt das Objekt mit den übergebenen Angaben an."""
        self.nach_id = {s.get(_W + "styleId"): s for s in wurzel.findall(_W + "style")}
        d = wurzel.find(_W + "docDefaults")
        self.rpr0 = d.find(f"{_W}rPrDefault/{_W}rPr") if d is not None else None
        self.ppr0 = d.find(f"{_W}pPrDefault/{_W}pPr") if d is not None else None
        self.standard = next((s.get(_W + "styleId") for s in wurzel.findall(_W + "style") if s.get(_W + "type") == "paragraph" and s.get(_W + "default") in ("1", "true")), None)

    def kette(self, stil_id: str | None) -> list:
        """Kette der Stile von der Wurzel bis zum Stil, Schleifen werden abgebrochen."""
        aus, gesehen = [], set()
        while stil_id and stil_id in self.nach_id and stil_id not in gesehen:
            gesehen.add(stil_id)
            e = self.nach_id[stil_id]
            aus.append(e)
            stil_id = _val(e.find(_W + "basedOn"))
        return aus[::-1]


def _rpr_dict(rpr) -> dict:
    """Zeichenformat aus den Eigenschaften eines Laufs."""
    f: dict = {}
    if rpr is None:
        return f
    for kind in rpr:
        n = _name(kind)
        if n not in E.ABGEBILDET["rPr"]:
            continue                                                  # Unbekanntes bleibt als ``docx_roh`` erhalten (``_Leser._roh``), solange es direkt am Lauf steht
        if n == "rFonts":
            familie = kind.get(_W + "ascii") or kind.get(_W + "hAnsi")
            if familie:
                f["schrift"] = familie
        elif n == "sz":
            if _zahl(_val(kind)):
                f["groesse_pt"] = _zahl(_val(kind)) / 2
        elif n == "b":
            f["fett"] = _an(kind)
        elif n == "i":
            f["kursiv"] = _an(kind)
        elif n in ("strike", "dstrike"):
            f["durchgestrichen"] = _an(kind)
        elif n == "caps":
            f["grossbuchstaben"] = _an(kind)
        elif n == "smallCaps":
            f["kapitaelchen"] = _an(kind)
        elif n == "u":
            f["unterstrichen"] = _val(kind) not in (None, "none")
        elif n == "spacing":                                          # Zeichenabstand: Twips → Bildpunkte nach jedem Zeichen (Art 1)
            w = _zahl(kind.get(_W + "val"))
            if w:
                f["zeichenabstand"], f["zeichenabstand_art"] = w / 15.0, 1
        elif n == "vertAlign":
            f["hoch_tief"] = {"superscript": "hoch", "subscript": "tief"}.get(_val(kind), "")
        elif n == "color":
            f["farbe"] = _farbe(_val(kind)) or ""
        elif n == "highlight":
            f["marker"] = _HIGHLIGHT.get(_val(kind), "")
        elif n == "shd":
            f["marker"] = _farbe(kind.get(_W + "fill")) or ""
    return f


def _ppr_dict(ppr) -> dict:
    """Absatzformat aus den Absatzeigenschaften."""
    f: dict = {}
    if ppr is None:
        return f
    for kind in ppr:
        n = _name(kind)
        if n == "pBdr":
            rahmen = absatzrahmen_aus_xml(kind)
            if rahmen:
                f["rahmen"] = rahmen
            continue
        if n not in E.ABGEBILDET["pPr"]:
            continue                                                  # Unbekanntes bleibt als ``docx_roh`` erhalten (``_Leser._roh``)
        if n == "jc":
            f["ausrichtung"] = {"center": "mitte", "right": "rechts", "end": "rechts", "both": "block", "distribute": "block"}.get(_val(kind), "links")
        elif n == "ind":
            for quelle, name in (("left", "einzug_links"), ("start", "einzug_links"), ("right", "einzug_rechts"), ("end", "einzug_rechts")):
                if _zahl(kind.get(_W + quelle)) is not None:
                    f[name] = _zahl(kind.get(_W + quelle)) * PX_JE_TWIP
            if _zahl(kind.get(_W + "firstLine")):
                f["einzug_erste"] = _zahl(kind.get(_W + "firstLine")) * PX_JE_TWIP
            if _zahl(kind.get(_W + "hanging")):
                f["einzug_erste"] = -_zahl(kind.get(_W + "hanging")) * PX_JE_TWIP
        elif n == "spacing":
            for quelle, name in (("before", "abstand_vor"), ("after", "abstand_nach")):
                if _zahl(kind.get(_W + quelle)) is not None:
                    f[name] = _zahl(kind.get(_W + quelle)) * PX_JE_TWIP
            linie, regel = _zahl(kind.get(_W + "line")), kind.get(_W + "lineRule") or "auto"
            if linie:
                if regel == "auto":
                    f["zeilenabstand_art"], f["zeilenabstand"] = "vielfach", linie / 240.0
                else:
                    f["zeilenabstand_art"], f["zeilenabstand"] = ("genau" if regel == "exact" else "mindestens"), linie * PX_JE_TWIP
        elif n == "pageBreakBefore":
            f["seitenumbruch_vor"] = _an(kind)
        elif n == "outlineLvl":
            ebene = _zahl(_val(kind))
            if ebene is not None and 0 <= ebene < 9:
                f["gliederungsebene"] = int(ebene) + 1
        elif n == "bidi":
            f["richtung"] = "rtl" if _an(kind) else "ltr"
        elif n == "shd":
            f["hintergrund"] = _farbe(kind.get(_W + "fill")) or ""
        elif n == "numPr":
            f["_num"] = (_val(kind.find(_W + "numId")), _val(kind.find(_W + "ilvl")))
        elif n == "tabs":
            f["_tabs"] = [(_zahl(k.get(_W + "pos"), 0.0), k.get(_W + "val"), k.get(_W + "leader")) for k in kind.findall(_W + "tab")]
    return f


def _bereinigt(f: dict) -> dict:
    """Format ohne leere Werte."""
    return {k: v for k, v in f.items() if v not in (False, "", None) or k in ("einzug_links", "einzug_rechts", "abstand_vor", "abstand_nach", "einzug_erste")}
