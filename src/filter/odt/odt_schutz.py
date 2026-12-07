"""Dokumentschutz in ODT: die Angaben als benutzerdefinierte Eigenschaft in ``meta.xml``, freigegebene Absätze als Attribut in einem eigenen
Namensraum. Andere Programme kennen beides nicht; den Schutz setzt Lunivo durch."""
from __future__ import annotations

import json
from xml.sax.saxutils import escape

import core.dokument.schutz as S
from filter.odt.odt_xml import _q

EIGENSCHAFT = "LunivoSchutz"
NAMENSRAUM = "urn:lunivo:office:1.0"
FREI_ATTRIBUT = f' xmlns:lunivo="{NAMENSRAUM}" lunivo:frei="true"'
_FREI = f"{{{NAMENSRAUM}}}frei"


def mit_schutz(dokument, meta_xml: str) -> str:
    """``meta.xml`` um die Schutzangaben ergänzen (unverändert, wenn das Dokument nicht geschützt ist)."""
    s = S.von_dokument(dokument)
    if not s.aktiv:
        return meta_xml
    wert = escape(json.dumps(S.als_angaben(s), ensure_ascii=False))
    eintrag = f'<meta:user-defined meta:name="{EIGENSCHAFT}">{wert}</meta:user-defined>'
    return meta_xml.replace("</office:meta>", eintrag + "</office:meta>")


def lesen(meta_element) -> dict:
    """→ Angaben für ``dokument.eigenschaften["schutz"]``; leer, wenn die Datei nicht geschützt ist."""
    if meta_element is None:
        return {}
    for e in meta_element.iter(_q("meta:user-defined")):
        if e.get(_q("meta:name")) == EIGENSCHAFT:
            try:
                s = S.von_angaben(json.loads(e.text or "{}"))
            except (ValueError, TypeError, AttributeError):
                return {}
            return S.als_angaben(s) if s.aktiv else {}
    return {}


def ist_freigegeben(absatz_element) -> bool:
    """Wahr, wenn der Absatz für die Bearbeitung freigegeben ist."""
    return absatz_element.get(_FREI) == "true"
