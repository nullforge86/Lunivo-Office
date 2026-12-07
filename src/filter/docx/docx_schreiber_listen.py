"""DOCX-Schreiber, Teil Listen: die Listen des Modells als ``w:abstractNum`` und ``w:num`` in ``numbering.xml``."""
from __future__ import annotations

from filter.docx.docx_schreiber_hilfen import _PLATZHALTER, _PUNKT, _ZAHLENART, _xml


class SchreiberListen:
    """Schreibt Listen und Nummerierungen in ein DOCX."""
    def _numbering_teil(self):
        """Teil der Nummerierung im Dokument."""
        if self._numbering is None:
            self._numbering = self.d.part.numbering_part.element
        return self._numbering

    def _abstrakte_liste(self, lid: int) -> int:
        """Abstrakte Listendefinition zur Liste."""
        from lxml import etree
        from docx.oxml.ns import qn
        if lid in self.abstrakt:
            return self.abstrakt[lid]
        wurzel = self._numbering_teil()
        belegt = [int(e.get(qn("w:abstractNumId"))) for e in wurzel.findall(qn("w:abstractNum"))]
        nr = max(belegt + [-1]) + 1
        definition = self.dok.listen[lid]
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        ebenen = []
        for n in range(9):
            e = definition.ebenen[min(n, len(definition.ebenen) - 1)] if definition.ebenen else None
            stil = e.stil if e is not None else "disc"
            links = round((e.einzug if e is not None and e.einzug else 6.35 * (n + 1)) * 1440 / 25.4)
            haengend = round(((e.einzug - e.ausr) if e is not None and e.einzug and e.einzug > e.ausr else 6.35) * 1440 / 25.4)
            if stil in _ZAHLENART:
                text = e.format.translate({ord(c): f"%{i + 1}" for i, c in enumerate(_PLATZHALTER)}) if e is not None and e.format else f"%{n + 1}."
                art, start = _ZAHLENART[stil], e.start if e is not None else 1
            else:
                text = (e.zeichen if e is not None and e.zeichen else None) or _PUNKT.get(stil, "•")
                art, start = "bullet", 1
            ebenen.append(f'<w:lvl w:ilvl="{n}"><w:start w:val="{start}"/><w:numFmt w:val="{art}"/><w:lvlText w:val="{_xml(text)}"/><w:lvlJc w:val="left"/>'
                          f'<w:pPr><w:ind w:left="{links}" w:hanging="{haengend}"/></w:pPr></w:lvl>')
        xml = f'<w:abstractNum {ns} w:abstractNumId="{nr}"><w:multiLevelType w:val="multilevel"/>{"".join(ebenen)}</w:abstractNum>'
        element = etree.fromstring(xml)
        erste_num = wurzel.find(qn("w:num"))
        (erste_num.addprevious(element) if erste_num is not None else wurzel.append(element))
        self.abstrakt[lid] = nr
        return nr

    def _num(self, lid: int, neu_bei: int | None = None) -> int:
        """Nummerierungsinstanz der Liste; optional mit Neubeginn."""
        from lxml import etree
        from docx.oxml.ns import qn
        if lid in self.listen_num and neu_bei is None:
            return self.listen_num[lid]
        wurzel = self._numbering_teil()
        belegt = [int(e.get(qn("w:numId"))) for e in wurzel.findall(qn("w:num"))]
        num_id = max(belegt + [0]) + 1
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        ueberschreiben = f'<w:lvlOverride w:ilvl="0"><w:startOverride w:val="{neu_bei}"/></w:lvlOverride>' if neu_bei is not None else ""
        wurzel.append(etree.fromstring(f'<w:num {ns} w:numId="{num_id}"><w:abstractNumId w:val="{self._abstrakte_liste(lid)}"/>{ueberschreiben}</w:num>'))
        self.listen_num[lid] = num_id
        return num_id
