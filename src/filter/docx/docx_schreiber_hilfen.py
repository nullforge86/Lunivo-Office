"""Gemeinsame Werte und Hilfen des DOCX-Schreibers: Maßumrechnung, die Namen der abgebildeten Formate, die Reihenfolge der Elemente nach
dem Schema, die Prüfung vor dem Schreiben und kleine Umsetzer (Farbe, Textmarkenname, XML-Text)."""
from __future__ import annotations

import re

from core.dokument import Dokument
from core.dokument.abschnitte import PageSettings

PT_JE_PX = 0.75
EMU_JE_PX = 9525
TWIP_JE_PX = 15
TWIP_FREIE_TABELLE = 120              # Abstand zwischen einer frei platzierten Tabelle und dem Text daneben (8 px, wie ``FREIE_TABELLE_ABSTAND`` im Layout)

_STIL = {"Standard": "Normal", "Titel": "Title", "Untertitel": "Subtitle", "Zitat": "Quote", "Kein Abstand": "No Spacing",
         **{f"Überschrift {n}": f"Heading {n}" for n in range(1, 10)}}
_ZEICHEN = {"schrift", "groesse_pt", "fett", "kursiv", "unterstrichen", "durchgestrichen", "hoch_tief", "farbe", "marker", "link", "kapitaelchen",
            "grossbuchstaben", "sprache", "tooltip", "gewicht", "vorlage", "docx_roh", "docx_sdt"}
_ABSATZ = {"vorlage", "ausrichtung", "einzug_links", "einzug_rechts", "einzug_erste", "abstand_vor", "abstand_nach", "zeilenabstand_art", "zeilenabstand",
           "seitenumbruch_vor", "hintergrund", "gliederungsebene", "liste_start", "tabstopps", "tabfuell", "rahmen", "richtung", "optionen", "docx_roh", "docx_sdt", "frei",
           "beschriftung"}                  # Beschriftung: ihre Bezeichnung steht im Feld ``SEQ Abbildung …`` des Absatzes, der Leser erkennt sie daran wieder
_ERWEITERT = {"effekt", "ruby", "umschlossen", "unter_art", "unter_farbe", "doppelt_durch", "zeichenabstand", "zeichenabstand_art", "skalierung", "versatz_pt", "unterschneidung", "versteckt", "raster",
              "font_asien", "font_komplex", "betonung"}                  # Zeichenformate, die ``_zeichen_erweitert`` schreibt
_UNTER_ART = {"doppelt": "double", "dick": "thick", "gepunktet": "dotted", "dick_gepunktet": "dottedHeavy", "gestrichelt": "dash", "dick_gestrichelt": "dashedHeavy",
              "lang": "dashLong", "dick_lang": "dashLongHeavy", "strichpunkt": "dotDash", "dick_strichpunkt": "dashDotHeavy", "strichpunktpunkt": "dotDotDash",
              "dick_strichpunktpunkt": "dashDotDotHeavy", "wellig": "wave", "dick_wellig": "wavyHeavy", "doppelwellig": "wavyDouble", "woerter": "words"}
_BETONUNG = {"punkt": "dot", "kreis": "circle", "komma": "comma", "unten": "underDot"}
_OBJEKT_DATEN = {"dekorativ", "original_format", "name", "fx"}
_SETTINGS_DANACH = ("w:compat", "w:docVars", "w:rsids", "w:mathPr", "w:themeFontLang", "w:clrSchemeMapping", "w:shapeDefaults", "w:decimalSymbol", "w:listSeparator")
_FORMEN = ("form", "textfeld")
_SEITE_ERLAUBT = {"border", "watermark", "docx_roh", "spalten", "spalten_abstand_mm", "spalten_linie", "spalten_raster_mm", "width_mm", "height_mm", "margin_top_mm", "margin_bottom_mm", "margin_left_mm", "margin_right_mm", "kopf_abstand_mm", "fuss_abstand_mm",
                  "header", "footer", "first_header", "first_footer", "diff_first", "bilder", "color", "zeilennummern", "zeilennummern_neu", "zeilennummern_start", "zeilennummern_intervall",
                  "zeilennummern_abstand_mm", "zeilennummern_leere_verstecken", "diff_even", "even_header",
                  "even_footer", "silbentrennung", "silben_sprache", "kopf_verknuepft", "fuss_verknuepft", "seiten_format", "seiten_start", "kapitel_ebene", "kapitel_trenner",
                  "genko", "textrichtung"}
_ZAHLENART = {"dezimal": "decimal", "klein": "lowerLetter", "gross": "upperLetter", "roem_klein": "lowerRoman", "roem_gross": "upperRoman"}
# Textrichtung des Fließtexts → ``w:textDirection`` des Abschnitts (waagerecht: ohne Angabe)
_TEXTRICHTUNG = {"senkrecht_rl": "tbRl", "senkrecht_lr": "tbLrV", "dreh90": "tbRlV", "dreh270": "btLr", "asiatisch270": "lrTbV"}
_PUNKT = {"disc": "•", "circle": "◦", "square": "▪"}
_PLATZHALTER = "①②③④⑤⑥⑦⑧⑨"
_RASTER = {"png", "jpeg", "gif", "bmp", "tiff"}
_ABSCHNITT_BEGINN = {"naechste": "NEW_PAGE", "fortlaufend": "CONTINUOUS", "gerade": "EVEN_PAGE", "ungerade": "ODD_PAGE"}


def _markenname(name: str) -> str:
    """Textmarken in Word: Buchstaben, Ziffern und Unterstrich, höchstens 40 Zeichen, nicht mit einer Ziffer beginnend."""
    s = re.sub(r"\W", "_", str(name))[:40] or "_"
    return s if not s[0].isdigit() else "_" + s[:39]


class _StilHuelle:
    """Ein Stil als Ziel für ``_absatzformat`` (das ``paragraph_format`` und das Element, an dem ``w:pPr`` hängt)."""

    def __init__(self, stil):
        """Legt das Objekt mit den übergebenen Angaben an."""
        self.paragraph_format, self._p = stil.paragraph_format, stil.element


class _Nicht(Exception):
    """Etwas, das dieser Schreiber nicht abbildet: der Aufrufer nimmt den bisherigen Weg."""


def _pruefen(dok: Dokument, page, meta: dict) -> None:
    """Dokument vor dem Schreiben prüfen."""
    if not isinstance(page, PageSettings):
        raise _Nicht("Seiteneinrichtung")
    if dok.quellen:
        raise _Nicht("Quellen")
    if meta.get("quellen") or meta.get("bilder_komprimieren") or meta.get("kompat"):
        raise _Nicht("Metadaten")
    standard = PageSettings()
    for ab in dok.abschnitte:
        for name in ab.seite.__dataclass_fields__:
            if name not in _SEITE_ERLAUBT and getattr(ab.seite, name) != getattr(standard, name):
                raise _Nicht(f"Seiteneinrichtung: {name}")
        for hf in (ab.seite.header, ab.seite.footer, ab.seite.first_header, ab.seite.first_footer):
            if hf.align in ("aussen", "innen") or hf.runs and "".join(r.get("text", "") for r in hf.runs) != hf.text:
                raise _Nicht("Kopf- und Fußzeile")
    if dok.eigenschaften.get("kennwort"):
        raise _Nicht("Kennwort")


_NACH_SHD = {
    "rPr": ("w:fitText", "w:vertAlign", "w:rtl", "w:cs", "w:em", "w:lang", "w:eastAsianLayout", "w:specVanish", "w:oMath", "w:rPrChange"),
    "pPr": ("w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap", "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi",
            "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc", "w:textDirection",
            "w:textAlignment", "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr", "w:pPrChange"),
    "tcPr": ("w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark", "w:headers", "w:cellIns", "w:cellDel", "w:cellMerge", "w:tcPrChange"),
}
_NACH_TCBORDERS = ("w:shd",) + _NACH_SHD["tcPr"]
_NACH_TBLBORDERS = ("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription", "w:tblPrChange")


def _einfuegen(eltern, element, nachfolger: tuple) -> None:
    """``element`` vor das erste vorhandene Nachfolgerelement setzen (Reihenfolge nach dem Schema), sonst ans Ende."""
    eltern.insert_element_before(element, *nachfolger)


def _themenschrift_entfernen(stil) -> None:
    """Die Schriftart eines Stils gilt nur, wenn keine Themenschrift (``asciiTheme`` …) darüber steht."""
    from docx.oxml.ns import qn
    rpr = stil.element.rPr
    fonts = rpr.rFonts if rpr is not None else None
    if fonts is not None:
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            fonts.attrib.pop(qn(a), None)


def _farbe(wert) -> str | None:
    """Farbe ohne ``#``; ``None``, wenn ungültig."""
    return wert[1:].upper() if isinstance(wert, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", wert) else None


def _xml(s: str) -> str:
    """Text für XML maskieren."""
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
