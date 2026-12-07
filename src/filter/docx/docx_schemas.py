"""Angefügte XML-Schemas in DOCX: ``w:attachedSchema`` in ``settings.xml`` (je Namensraum ein Element)."""
from __future__ import annotations

from docx.oxml import OxmlElement
from docx.oxml.ns import qn

_DANACH = ("w:themeFontLang", "w:clrSchemeMapping", "w:doNotIncludeSubdocsInStats", "w:doNotAutoCompressPictures", "w:forceUpgrade", "w:captions",
           "w:readModeInkLockDown", "w:smartTagType", "w:shapeDefaults", "w:doNotEmbedSmartTags", "w:decimalSymbol", "w:listSeparator")


def schreiben(dokument, einstellungen) -> None:
    """Die Schemas des Dokuments in das Element ``w:settings`` eintragen."""
    for alt in einstellungen.findall(qn("w:attachedSchema")):
        einstellungen.remove(alt)
    for uri in dokument.eigenschaften.get("xml_schemas") or ():
        el = OxmlElement("w:attachedSchema")
        el.set(qn("w:val"), str(uri))
        einstellungen.insert_element_before(el, *_DANACH)


def lesen(einstellungen) -> list[str]:
    """Angehängte XML-Schemas aus den Einstellungen."""
    return [u for u in (el.get(qn("w:val")) for el in einstellungen.findall(qn("w:attachedSchema"))) if u]
