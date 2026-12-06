"""Der Ausrichtungstabstopp der Kopf- und Fußzeile in DOCX: ``w:ptab`` in einem eigenen Lauf. Die Werte der Marke sind die von ``w:ptab``."""
from __future__ import annotations

from core.dokument.kopf_fusszeilen import tabstopp_marke, tabstopp_marken
from filter.docx.docx_leser_hilfen import _W


def tabstopp_schreiben(absatz, marke: str) -> None:
    """Den Tabstopp ``marke`` (mit Klammern) an den Absatz hängen."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    ausrichtung, bezug, fuellung = tabstopp_marken(marke)[0]
    ptab = OxmlElement("w:ptab")
    for name, wert in (("w:relativeTo", bezug), ("w:alignment", ausrichtung), ("w:leader", fuellung)):
        ptab.set(qn(name), wert)
    lauf = OxmlElement("w:r")
    lauf.append(ptab)
    absatz._p.append(lauf)


def tabstopp_lesen(ptab) -> str:
    """Die Marke zu einem ``w:ptab``; unbekannte Werte werden zu den Vorgaben."""
    return tabstopp_marke(ptab.get(_W + "alignment") or "left", ptab.get(_W + "relativeTo") or "margin", ptab.get(_W + "leader") or "none")
