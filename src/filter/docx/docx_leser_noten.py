"""DOCX-Leser, Teil Noten und Kommentare: die Texte aus ``footnotes.xml``, ``endnotes.xml`` und ``comments.xml``, der
Erledigt-Zustand der Kommentare (``commentsExtended.xml``) und die Notenverweise im Text."""
from __future__ import annotations

from core.dokument import Kommentar, Lauf, Note
from filter.docx.docx_leser_hilfen import _W, _Nicht


class LeserNoten:
    """Liest Fuß- und Endnoten sowie Kommentare aus einem DOCX."""
    def _teil(self, endung: str):
        """Der Dokumentteil zu einer Beziehung (``footnotes``, ``endnotes``, ``comments``) als XML-Wurzel, sonst ``None``."""
        from lxml import etree
        for rel in self.d.part.rels.values():
            if rel.reltype.endswith("/" + endung) and not rel.is_external:
                return etree.fromstring(rel.target_part.blob)
        return None

    def _noten_lesen(self, endung: str) -> dict:
        """Noten der Art einlesen."""
        wurzel = self._teil(endung)
        if wurzel is None:
            return {}
        kind = "footnote" if endung == "footnotes" else "endnote"
        aus = {}
        for n in wurzel.findall(_W + kind):
            if n.get(_W + "type") in ("separator", "continuationSeparator", "continuationNotice"):
                continue
            absaetze = ["".join(t.text or "" for t in p.iter(_W + "t")).strip() for p in n.findall(_W + "p")]
            aus[n.get(_W + "id")] = "\n".join(a for a in absaetze if a)
        return aus

    def _kommentare_lesen(self) -> dict:
        """Kommentare einlesen."""
        wurzel = self._teil("comments")
        if wurzel is None:
            return {}
        erledigt = self._kommentare_erledigt()
        w14 = "{http://schemas.microsoft.com/office/word/2010/wordml}paraId"
        aus = {}
        self.kommentar_geloest = set()
        for c in wurzel.findall(_W + "comment"):
            absaetze = ["".join(t.text or "" for t in p.iter(_W + "t")) for p in c.findall(_W + "p")]
            nummer = c.get(_W + "id")
            aus[nummer] = (c.get(_W + "author") or "", c.get(_W + "initials") or "", c.get(_W + "date") or "", "\n".join(absaetze))
            letzte = c.findall(_W + "p")[-1].get(w14) if c.findall(_W + "p") else None
            if letzte and letzte in erledigt:
                self.kommentar_geloest.add(nummer)
        return aus

    def _kommentare_erledigt(self) -> set:
        """Die ``paraId``s der als erledigt markierten Kommentare (``word/commentsExtended.xml``, ``w15:done``)."""
        from lxml import etree
        w15 = "{http://schemas.microsoft.com/office/word/2012/wordml}"
        for rel in self.d.part.rels.values():
            if rel.reltype.endswith("/commentsExtended") and not rel.is_external:
                wurzel = etree.fromstring(rel.target_part.blob)
                return {e.get(w15 + "paraId") for e in wurzel.findall(w15 + "commentEx") if e.get(w15 + "done") in ("1", "true")}
        return set()

    def _kommentar_id(self, nummer: str) -> int:
        """Kennung des Kommentars; Fehler, wenn er keinen Text hat."""
        if nummer not in self.kommentar_quelle:
            raise _Nicht("Kommentar ohne Text")
        if nummer not in self.kommentar_modell:
            autor, initialen, datum, text = self.kommentar_quelle[nummer]
            kid = self.dok.neue_id()
            self.dok.kommentare[kid] = Kommentar(kid, autor, initialen, datum, text, nummer in self.kommentar_geloest)
            self.kommentar_modell[nummer] = kid
        return self.kommentar_modell[nummer]

    def _note(self, kind, art: str, f: dict, aus: list) -> None:
        """Notenverweis in die Inhalte übernehmen."""
        text = self.noten_text[art].get(kind.get(_W + "id"))
        if text is None:
            raise _Nicht("Notenverweis ohne Note")
        nid = self.dok.neue_id()
        self.dok.noten.setdefault(art, {})[nid] = Note(nid, art, text)
        aus.append(Lauf("?", {**f, "note": f"{art}:{nid}", "hoch_tief": "hoch"}))
