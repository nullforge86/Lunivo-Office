"""DOCX-Leser, Teil Listen: ``numbering.xml`` lesen und die Listen der Datei mit allen Ebenen als ``ListenDefinition`` des
Modells anlegen."""
from __future__ import annotations

import re

from core.dokument import ListenDefinition, ListenEbene
from filter.docx.docx_leser_hilfen import _PLATZHALTER, _PUNKT, _W, _ZAHLENART, _Nicht, _val, _zahl


class LeserListen:
    """Liest Listen und Nummerierungen aus einem DOCX."""
    def _nummerierung(self) -> dict:
        """Nummerierungsdefinitionen des Dokuments."""
        try:
            teil = self.d.part.numbering_part
        except Exception:                                                          # noqa: BLE001 — kein numbering.xml
            return {}
        wurzel = teil.element
        abstrakt = {a.get(_W + "abstractNumId"): a for a in wurzel.findall(_W + "abstractNum")}
        aus = {}
        for n in wurzel.findall(_W + "num"):
            a = abstrakt.get(_val(n.find(_W + "abstractNumId")))
            if a is not None:
                aus[n.get(_W + "numId")] = (a, {o.get(_W + "ilvl"): _zahl(_val(o.find(_W + "startOverride")))
                                                for o in n.findall(_W + "lvlOverride") if o.find(_W + "startOverride") is not None})
        return aus

    def _liste(self, num_id: str) -> int:
        """Kennung der Liste zur Nummerierung."""
        if num_id not in self.nummern:
            raise _Nicht("Liste ohne Definition")
        a, ueberschreibt = self.nummern[num_id]
        schluessel = (a.get(_W + "abstractNumId"), tuple(sorted((k, v) for k, v in ueberschreibt.items() if v is not None)))
        if schluessel in self.listen:
            return self.listen[schluessel]
        lid = self.dok.neue_id()
        stufen = {l.get(_W + "ilvl"): l for l in a.findall(_W + "lvl")}
        ebenen = []
        for n in range(9):
            l = stufen.get(str(n))
            if l is None:
                ebenen.append(ListenEbene("disc"))
                continue
            art = _val(l.find(_W + "numFmt")) or "decimal"
            text = _val(l.find(_W + "lvlText")) or ""
            start = int(_zahl(_val(l.find(_W + "start")), 1) or 1)
            if str(n) in ueberschreibt and ueberschreibt[str(n)] is not None:
                start = int(ueberschreibt[str(n)])
            ind = l.find(f"{_W}pPr/{_W}ind")
            links = (_zahl(ind.get(_W + "left") or ind.get(_W + "start"), 0.0) if ind is not None else 0.0) * 25.4 / 1440
            haengend = (_zahl(ind.get(_W + "hanging"), 0.0) if ind is not None else 0.0) * 25.4 / 1440
            if art in _ZAHLENART:
                format = re.sub(r"%([1-9])", lambda m: _PLATZHALTER[int(m.group(1)) - 1], text)
                ebenen.append(ListenEbene(_ZAHLENART[art], format, start, links - haengend, links))
            elif art == "bullet":
                ebenen.append(ListenEbene(_PUNKT.get(text, "zeichen"), "", 1, links - haengend, links, text if text not in _PUNKT else ""))
            elif art == "none":                                                   # Ebene ohne Nummer und Zeichen
                ebenen.append(ListenEbene("zeichen", "", 1, links - haengend, links, ""))
            else:                                                                 # andere Zahlenarten (ordinal, Zahlwörter, fremde Schriften …): als Dezimalzahl, mit Meldung
                format = re.sub(r"%([1-9])", lambda m: _PLATZHALTER[int(m.group(1)) - 1], text)
                ebenen.append(ListenEbene("dezimal", format, start, links - haengend, links))
                self.report.warn(f"Die Zahlenart „{art}“ einer Liste wird als gewöhnliche Nummerierung dargestellt.")
        self.dok.listen[lid] = ListenDefinition(lid, ebenen)
        self.listen[schluessel] = lid
        return lid
