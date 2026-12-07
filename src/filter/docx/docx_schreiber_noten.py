"""DOCX-Schreiber, Teil Noten und Kommentare: Notenverweise im Text, ``footnotes.xml`` und ``endnotes.xml``, Kommentare und ihr
Erledigt-Zustand (``commentsExtended.xml``)."""
from __future__ import annotations

import filter.docx.docx_erhalt as E
from filter.docx.docx_schreiber_hilfen import _Nicht


class SchreiberNoten:
    """Schreibt Fuß- und Endnoten sowie Kommentare in ein DOCX."""
    def _notenreferenz(self, para, marke: str, f: dict) -> None:
        """Das Notenzeichen im Text als Verweis auf die Fuß- oder Endnote (Text der Note steht in ``footnotes.xml`` bzw. ``endnotes.xml``)."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        art, _, nummer = marke.partition(":")
        if art not in ("f", "e") or not nummer.isdigit() or int(nummer) not in self.dok.noten.get(art, {}):
            raise _Nicht("Notenverweis ohne Note")
        ids = self.noten_ids[art]
        n = ids.setdefault(int(nummer), len(ids) + 1)
        run = para.add_run()
        run.font.superscript = True
        ref = OxmlElement("w:footnoteReference" if art == "f" else "w:endnoteReference")
        ref.set(qn("w:id"), str(n))
        run._r.append(ref)

    def _noten_teile(self) -> None:
        """``footnotes.xml`` und ``endnotes.xml`` mit den Texten der Noten; Trennlinien haben die Nummern −1 und 0, die Noten zählen ab 1."""
        from xml.sax.saxutils import escape
        from docx.opc.constants import CONTENT_TYPE as CT, RELATIONSHIP_TYPE as RT
        from docx.opc.packuri import PackURI
        from docx.opc.part import Part
        w = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        for art, wurzel, kind, ref, ct, rt, datei in (("f", "footnotes", "footnote", "footnoteRef", CT.WML_FOOTNOTES, RT.FOOTNOTES, "footnotes.xml"),
                                                       ("e", "endnotes", "endnote", "endnoteRef", CT.WML_ENDNOTES, RT.ENDNOTES, "endnotes.xml")):
            if not self.noten_ids[art]:
                continue
            teile = [f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:{wurzel} xmlns:w="{w}">',
                     f'<w:{kind} w:type="separator" w:id="-1"><w:p><w:r><w:separator/></w:r></w:p></w:{kind}>',
                     f'<w:{kind} w:type="continuationSeparator" w:id="0"><w:p><w:r><w:continuationSeparator/></w:r></w:p></w:{kind}>']
            for modell_id, n in sorted(self.noten_ids[art].items(), key=lambda kv: kv[1]):
                text = self.dok.noten[art][modell_id].text
                absaetze = []
                for i, zeile in enumerate(text.split("\n")):
                    marke = f'<w:r><w:rPr><w:vertAlign w:val="superscript"/></w:rPr><w:{ref}/></w:r>' if i == 0 else ""
                    absaetze.append(f'<w:p>{marke}<w:r><w:t xml:space="preserve">{" " if i == 0 else ""}{escape(zeile)}</w:t></w:r></w:p>')
                teile.append(f'<w:{kind} w:id="{n}">{"".join(absaetze)}</w:{kind}>')
            teile.append(f"</w:{wurzel}>")
            teil = Part(PackURI(f"/word/{datei}"), ct, "".join(teile).encode("utf-8"), self.d.part.package)
            self.d.part.relate_to(teil, rt)

    def _kommentare(self) -> None:
        """Kommentare in den Kommentarteil schreiben."""
        geloest: list = []
        for kid, laeufe in self.kommentar_laeufe.items():
            k = self.dok.kommentare.get(kid)
            if k is None or not laeufe:
                continue
            c = self.d.add_comment(runs=laeufe[0] if len(laeufe) == 1 else (laeufe[0], laeufe[-1]), text=k.text, author=k.autor or "Lunivo Writer", initials=k.initialen or "")
            if k.geloest:
                geloest.append(c)
        if geloest:
            self._kommentare_erweitert(geloest)

    def _kommentare_erweitert(self, kommentare: list) -> None:
        """Gelöste Kommentare als ``word/commentsExtended.xml`` (``w15:done``), verknüpft über die ``w14:paraId`` des letzten Absatzes des Kommentars."""
        from docx.opc.packuri import PackURI
        from docx.opc.part import Part
        w, w14, w15 = E.W_NS, "http://schemas.microsoft.com/office/word/2010/wordml", "http://schemas.microsoft.com/office/word/2012/wordml"
        eintraege = []
        for n, c in enumerate(kommentare, 1):
            absaetze = c._comment_elm.findall("{%s}p" % w)
            if not absaetze:
                continue
            pid = f"{0x20000000 + n:08X}"
            absaetze[-1].set("{%s}paraId" % w14, pid)
            eintraege.append(f'<w15:commentEx w15:paraId="{pid}" w15:done="1"/>')
        if not eintraege:
            return
        xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w15:commentsEx xmlns:w15="{w15}">{"".join(eintraege)}</w15:commentsEx>'
        teil = Part(PackURI("/word/commentsExtended.xml"), "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsExtended+xml",
                    xml.encode("utf-8"), self.d.part.package)
        self.d.part.relate_to(teil, "http://schemas.microsoft.com/office/2011/relationships/commentsExtended")
