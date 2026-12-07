"""Ein einfaches Tabellenblatt als XLSX-Datei schreiben und lesen: Zeilen aus Texten und Zahlen, sonst nichts.

Gedacht für den Austausch kleiner Datentabellen mit einem Tabellenprogramm (Diagrammdaten). Geschrieben wird ein Blatt mit Texten und Zahlen;
gelesen wird das erste Blatt einer Arbeitsmappe, wie Tabellenprogramme sie speichern (gemeinsame Zeichenketten, Formeln mit ihrem letzten
Ergebnis, Lücken zwischen den Zellen). Formate, Formeln und weitere Blätter bleiben unbeachtet. Nur die Standardbibliothek; Qt-frei."""
from __future__ import annotations

import posixpath
import re
import zipfile
from collections.abc import Sequence
from xml.etree import ElementTree
from xml.sax.saxutils import escape

Zelle = str | float | None
Zeilen = list[list[Zelle]]

BLATTNAME = "Tabelle1"
GROESSE_MAX = 20 * 1024 * 1024          # größer entpackt wird keine Datei gelesen (Schutz vor gepackten Riesen)
ZELLEN_MAX = 200_000                    # mehr Zellen liest der Filter nicht
SPALTEN_MAX = 16384                     # so viele Spalten kennt das Format (A bis XFD)

_HAUPT = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
_BEZUG = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
_PAKET = "http://schemas.openxmlformats.org/package/2006/relationships"
_ZELLBEZUG = re.compile(r"([A-Za-z]+)(\d+)")

_INHALTSTYPEN = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                 '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                 '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                 '</Types>')
_WURZELBEZUEGE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                  f'<Relationships xmlns="{_PAKET}">'
                  f'<Relationship Id="rId1" Type="{_BEZUG}/officeDocument" Target="xl/workbook.xml"/>'
                  '</Relationships>')
_MAPPENBEZUEGE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                  f'<Relationships xmlns="{_PAKET}">'
                  f'<Relationship Id="rId1" Type="{_BEZUG}/worksheet" Target="worksheets/sheet1.xml"/>'
                  f'<Relationship Id="rId2" Type="{_BEZUG}/styles" Target="styles.xml"/>'
                  '</Relationships>')
_FORMATE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<styleSheet xmlns="{_HAUPT}">'
            '<fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts>'
            '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
            '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/></cellXfs>'
            '</styleSheet>')


class XlsxFehler(Exception):
    """Die Datei lässt sich nicht als Tabellenblatt lesen oder schreiben – der Text ist für Anwender gedacht."""


# ---- Schreiben ---------------------------------------------------------------------------------------------------------------------
def _spaltenname(nummer: int) -> str:
    """Spalte 0 → ``A``, 25 → ``Z``, 26 → ``AA``."""
    name = ""
    nummer += 1
    while nummer:
        nummer, rest = divmod(nummer - 1, 26)
        name = chr(ord("A") + rest) + name
    return name


def _zelle_xml(bezug: str, wert: Zelle) -> str:
    """Zelle als XML; leere Zellen entfallen."""
    if wert is None or wert == "":
        return ""
    if isinstance(wert, bool) or not isinstance(wert, (int, float)):
        return f'<c r="{bezug}" t="inlineStr"><is><t xml:space="preserve">{escape(str(wert))}</t></is></c>'
    return f'<c r="{bezug}"><v>{float(wert)!r}</v></c>'


def tabelle_schreiben(pfad: str, zeilen: Sequence[Sequence[Zelle]], blattname: str = BLATTNAME) -> None:
    """``zeilen`` als einziges Blatt einer neuen Arbeitsmappe nach ``pfad`` schreiben: Zahlen als Zahlen, alles andere als Text, leere Zellen fehlen."""
    reihen = []
    for z, zeile in enumerate(zeilen, start=1):
        zellen = "".join(_zelle_xml(f"{_spaltenname(s)}{z}", wert) for s, wert in enumerate(zeile))
        reihen.append(f'<row r="{z}">{zellen}</row>')
    blatt = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
             f'<worksheet xmlns="{_HAUPT}"><sheetData>{"".join(reihen)}</sheetData></worksheet>')
    mappe = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
             f'<workbook xmlns="{_HAUPT}" xmlns:r="{_BEZUG}"><sheets>'
             f'<sheet name="{escape(blattname, {chr(34): "&quot;"})}" sheetId="1" r:id="rId1"/></sheets></workbook>')
    try:
        with zipfile.ZipFile(pfad, "w", zipfile.ZIP_DEFLATED) as z:
            for name, inhalt in (("[Content_Types].xml", _INHALTSTYPEN), ("_rels/.rels", _WURZELBEZUEGE), ("xl/workbook.xml", mappe),
                                 ("xl/_rels/workbook.xml.rels", _MAPPENBEZUEGE), ("xl/styles.xml", _FORMATE), ("xl/worksheets/sheet1.xml", blatt)):
                z.writestr(name, inhalt)
    except OSError as fehler:
        raise XlsxFehler(f"Die Tabelle lässt sich nicht schreiben: {fehler.strerror or fehler}") from fehler


# ---- Lesen -------------------------------------------------------------------------------------------------------------------------
def _spaltennummer(name: str) -> int:
    """Spaltennummer zum Buchstabennamen (A = 1)."""
    nummer = 0
    for zeichen in name.upper():
        nummer = nummer * 26 + ord(zeichen) - ord("A") + 1
    return nummer - 1


def _teil(z: zipfile.ZipFile, name: str) -> ElementTree.Element:
    """XML-Teil aus dem Paket lesen."""
    return ElementTree.fromstring(z.read(name))


def _erstes_blatt(z: zipfile.ZipFile) -> str:
    """Der Name des ersten Blatts im Archiv, gefunden über Arbeitsmappe und ihre Bezüge."""
    mappe = _teil(z, "xl/workbook.xml")
    blatt = mappe.find(f"{{{_HAUPT}}}sheets/{{{_HAUPT}}}sheet")
    if blatt is None:
        raise XlsxFehler("Die Arbeitsmappe enthält kein Tabellenblatt.")
    kennung = blatt.get(f"{{{_BEZUG}}}id")
    for bezug in _teil(z, "xl/_rels/workbook.xml.rels"):
        if bezug.get("Id") == kennung:
            ziel = bezug.get("Target", "")
            return ziel.lstrip("/") if ziel.startswith("/") else posixpath.normpath(posixpath.join("xl", ziel))
    raise XlsxFehler("Das Tabellenblatt der Arbeitsmappe ist nicht auffindbar.")


def _zeichenketten(z: zipfile.ZipFile) -> list[str]:
    """Die gemeinsamen Zeichenketten der Arbeitsmappe (ein Text darf aus mehreren formatierten Stücken bestehen)."""
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    return ["".join(t.text or "" for t in eintrag.iter(f"{{{_HAUPT}}}t")) for eintrag in _teil(z, "xl/sharedStrings.xml")]


def _zellwert(zelle: ElementTree.Element, zeichenketten: list[str]) -> Zelle:
    """Wert einer Zelle mit Auflösung gemeinsamer Zeichenketten."""
    art = zelle.get("t", "n")
    if art == "inlineStr":
        return "".join(t.text or "" for t in zelle.iter(f"{{{_HAUPT}}}t"))
    wert = zelle.find(f"{{{_HAUPT}}}v")
    if wert is None or wert.text is None:
        return None
    if art == "s":
        nummer = int(wert.text)
        return zeichenketten[nummer] if 0 <= nummer < len(zeichenketten) else ""
    if art in ("str", "e"):
        return wert.text
    try:
        return float(wert.text)
    except ValueError:
        return wert.text


def tabelle_lesen(pfad: str) -> Zeilen:
    """Das erste Blatt der Arbeitsmappe ``pfad`` als Zeilen: Zahlen als ``float``, Texte als ``str``, leere Zellen als ``None``.
    Jede Zeile reicht bis zu ihrer letzten belegten Zelle; leere Zeilen am Ende entfallen."""
    try:
        with zipfile.ZipFile(pfad) as z:
            if sum(eintrag.file_size for eintrag in z.infolist()) > GROESSE_MAX:
                raise XlsxFehler("Die Tabelle ist zu groß.")
            zeichenketten = _zeichenketten(z)
            blatt = _teil(z, _erstes_blatt(z))
    except (OSError, KeyError, zipfile.BadZipFile, ElementTree.ParseError) as fehler:
        raise XlsxFehler(f"Die Tabelle lässt sich nicht lesen: {fehler}") from fehler
    zeilen: dict[int, dict[int, Zelle]] = {}
    gelesen = 0
    for nr, zeile in enumerate(blatt.iter(f"{{{_HAUPT}}}row")):
        zeilennummer = int(zeile.get("r") or nr + 1) - 1
        for lage, zelle in enumerate(zeile.iter(f"{{{_HAUPT}}}c")):
            treffer = _ZELLBEZUG.fullmatch(zelle.get("r") or "")
            spalte = _spaltennummer(treffer.group(1)) if treffer else lage
            gelesen += 1
            if gelesen > ZELLEN_MAX or spalte >= SPALTEN_MAX:
                raise XlsxFehler("Die Tabelle ist zu groß.")
            wert = _zellwert(zelle, zeichenketten)
            if wert is not None and wert != "":
                zeilen.setdefault(zeilennummer, {})[spalte] = wert
    if not zeilen:
        return []
    return [[zeilen.get(z, {}).get(s) for s in range(max(zeilen.get(z, {-1: None})) + 1)] for z in range(max(zeilen) + 1)]
