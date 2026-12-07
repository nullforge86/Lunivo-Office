"""Dokumentschutz in DOCX: ``w:documentProtection`` in ``settings.xml``, die erlaubten Formatvorlagen als Dokumentvariable und freigegebene
Absätze als ``w:permStart``/``w:permEnd`` (für alle Benutzer)."""
from __future__ import annotations

import json

from docx.oxml import OxmlElement
from docx.oxml.ns import qn

import core.dokument.schutz as S
from filter.docx.docx_schreiber_hilfen import _SETTINGS_DANACH

ART_NACH_DOCX = {S.LESEN: "readOnly", S.AENDERUNGEN: "trackedChanges", S.KOMMENTARE: "comments", S.FORMULARE: "forms"}
ART_AUS_DOCX = {v: k for k, v in ART_NACH_DOCX.items()}
VARIABLE = "LunivoErlaubteVorlagen"
_SCHUTZ_DAVOR = ("w:autoFormatOverride", "w:styleLockTheme", "w:styleLockQFSet", "w:defaultTabStop", "w:autoHyphenation",
                 "w:characterSpacingControl", "w:displayBackgroundShape", "w:evenAndOddHeaders", *_SETTINGS_DANACH)
_AN = ("1", "true", "on")


def schreiben(dokument, einstellungen) -> None:
    """Den Schutz des Dokuments in das Element ``w:settings`` eintragen."""
    s = S.von_dokument(dokument)
    for alt in einstellungen.findall(qn("w:documentProtection")):
        einstellungen.remove(alt)
    if not s.aktiv:
        return
    el = OxmlElement("w:documentProtection")
    if s.art:
        el.set(qn("w:edit"), ART_NACH_DOCX[s.art])
        el.set(qn("w:enforcement"), "1")
    if s.formate:
        el.set(qn("w:formatting"), "1")
    if s.kennwort:
        el.set(qn("w:algorithmName"), "SHA-512")
        el.set(qn("w:hashValue"), s.kennwort["wert"])
        el.set(qn("w:saltValue"), s.kennwort["salz"])
        el.set(qn("w:spinCount"), str(s.kennwort["runden"]))
    einstellungen.insert_element_before(el, *_SCHUTZ_DAVOR)
    if s.formate:
        variablen = einstellungen.find(qn("w:docVars"))
        if variablen is None:
            variablen = OxmlElement("w:docVars")
            einstellungen.insert_element_before(variablen, *_SETTINGS_DANACH[2:])
        v = OxmlElement("w:docVar")
        v.set(qn("w:name"), VARIABLE); v.set(qn("w:val"), json.dumps(list(s.vorlagen), ensure_ascii=False))
        variablen.append(v)


def lesen(einstellungen) -> dict:
    """→ Angaben für ``dokument.eigenschaften["schutz"]``; leer, wenn die Datei nicht geschützt ist."""
    el = einstellungen.find(qn("w:documentProtection"))
    if el is None:
        return {}
    art = ART_AUS_DOCX.get(el.get(qn("w:edit")), "") if el.get(qn("w:enforcement")) in _AN else ""
    kennwort = {}
    if el.get(qn("w:algorithmName")) == "SHA-512" and el.get(qn("w:hashValue")):
        runden = el.get(qn("w:spinCount")) or "0"
        kennwort = {"wert": el.get(qn("w:hashValue")), "salz": el.get(qn("w:saltValue")) or "", "runden": int(runden) if runden.isdigit() else -1}
    vorlagen: list = []
    for v in einstellungen.iter(qn("w:docVar")):
        if v.get(qn("w:name")) == VARIABLE:
            try:
                vorlagen = [str(n) for n in json.loads(v.get(qn("w:val")) or "[]")]
            except (ValueError, TypeError):
                vorlagen = []
    s = S.Schutz(art, el.get(qn("w:formatting")) in _AN, tuple(vorlagen), kennwort)
    return S.als_angaben(s) if s.aktiv else {}


def absatz_freigeben(absatz_element, nummer: int) -> None:
    """Den Inhalt eines Absatzes als für alle bearbeitbaren Bereich auszeichnen."""
    anfang, ende = OxmlElement("w:permStart"), OxmlElement("w:permEnd")
    anfang.set(qn("w:id"), str(nummer)); anfang.set(qn("w:edGrp"), "everyone"); ende.set(qn("w:id"), str(nummer))
    eigenschaften = absatz_element.find(qn("w:pPr"))
    absatz_element.insert(0 if eigenschaften is None else 1, anfang)
    absatz_element.append(ende)


def ist_freigegeben(absatz_element) -> bool:
    """Wahr, wenn der Absatz für alle Benutzer freigegeben ist."""
    return any(p.get(qn("w:edGrp")) == "everyone" for p in absatz_element.findall(qn("w:permStart")))
