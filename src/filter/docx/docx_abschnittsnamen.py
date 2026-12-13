"""Namen der Abschnitte (Navigationsleiste ▸ Abschnitte ▸ Umbenennen) in DOCX.

Word und WPS kennen keinen Namen je Abschnitt. Die vergebenen Namen stehen deshalb als Dokumentvariable ``LunivoAbschnittsnamen`` in
``settings.xml`` — eine Liste mit einem Eintrag je Abschnitt, leer für unbenannte; ebenso wie Genko (``docx_genko.py``) und die erlaubten
Vorlagen des Dokumentschutzes (``docx_schutz.py``)."""
from __future__ import annotations

import json

from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from filter.docx.docx_schreiber_hilfen import _SETTINGS_DANACH

VARIABLE = "LunivoAbschnittsnamen"


def schreiben(dokument, einstellungen) -> None:
    """Die Namen der Abschnitte in ``einstellungen`` (``w:settings``) eintragen; hat kein Abschnitt einen, nichts."""
    for v in list(einstellungen.iter(qn("w:docVar"))):
        if v.get(qn("w:name")) == VARIABLE:
            v.getparent().remove(v)
    namen = [a.name for a in dokument.abschnitte]
    if not any(namen):
        return
    variablen = einstellungen.find(qn("w:docVars"))
    if variablen is None:
        variablen = OxmlElement("w:docVars")
        einstellungen.insert_element_before(variablen, *_SETTINGS_DANACH[2:])
    v = OxmlElement("w:docVar")
    v.set(qn("w:name"), VARIABLE); v.set(qn("w:val"), json.dumps(namen, ensure_ascii=False))
    variablen.append(v)


def lesen(einstellungen) -> list[str]:
    """Die Namen je Abschnitt aus der Dokumentvariablen; leer, wenn die Datei keine (oder keine lesbaren) hat."""
    for v in einstellungen.iter(qn("w:docVar")):
        if v.get(qn("w:name")) != VARIABLE:
            continue
        try:
            namen = json.loads(v.get(qn("w:val")) or "")
        except ValueError:
            return []
        return [n if isinstance(n, str) else "" for n in namen] if isinstance(namen, list) else []
    return []
