"""DOCX-Schreiber, Teil Absatz: Absatzformat, Läufe (mit Änderungsverfolgung und Verknüpfungen), umschlossene Zeichen, phonetische
Leitzeichen, Textmarken, Felder und Inhaltssteuerelemente im Absatz."""
from __future__ import annotations

import re

from docx.shared import Pt

from core.dokument import Absatz, InlineObjekt, Lauf
from core.formatvorlagen import wirksames_absatzformat, wirksames_zeichenformat
import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from filter.docx.docx_schreiber_hilfen import PT_JE_PX, _ABSATZ, _STIL, _Nicht, _farbe, _markenname
from core.formatierung.absatz import ELEMENTFOLGE, aus_text as optionen_aus_text, in_ppr
from filter.docx.docx_rahmen import absatzrahmen_zu_xml


from filter.docx.docx_schutz import absatz_freigeben


INITIALE_ZEILEN = 3                       # Höhe der Initiale in Zeilen, wenn das Format keine nennt
INITIALE_GRUNDGROESSE_PT = 11.0           # Schriftgröße des Absatzes, wenn weder Lauf noch Dokument eine nennen
INITIALE_FAKTOR = 1.4                     # Schriftgröße des Buchstabens je Zeile (Vielfaches der Grundgröße), wie Word sie anlegt
MM_JE_ZOLL = 25.4
TWIP_JE_ZOLL = 1440


class SchreiberAbsatz:
    """Schreibt Absätze und ihre Inhalte in ein DOCX."""
    def _absatzformat(self, para, f: dict) -> None:
        """Absatzformat auf den Absatz anwenden."""
        from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
        for k in f:
            if k not in _ABSATZ:
                raise _Nicht(f"Absatzformat {k}")
        pf = para.paragraph_format
        ausr = {"links": WD_ALIGN_PARAGRAPH.LEFT, "mitte": WD_ALIGN_PARAGRAPH.CENTER, "rechts": WD_ALIGN_PARAGRAPH.RIGHT, "block": WD_ALIGN_PARAGRAPH.JUSTIFY}
        if f.get("ausrichtung") in ausr:
            pf.alignment = ausr[f["ausrichtung"]]
        for name, ziel in (("einzug_links", "left_indent"), ("einzug_rechts", "right_indent"), ("einzug_erste", "first_line_indent"),
                           ("abstand_vor", "space_before"), ("abstand_nach", "space_after")):
            if f.get(name):
                setattr(pf, ziel, Pt(float(f[name]) * PT_JE_PX))
        art, wert = f.get("zeilenabstand_art"), f.get("zeilenabstand")
        if art in ("vielfach", "vielfaches") and wert:
            pf.line_spacing = float(wert) if float(wert) <= 10 else float(wert) / 100.0
        elif art == "genau" and wert:
            pf.line_spacing, pf.line_spacing_rule = Pt(float(wert) * PT_JE_PX), WD_LINE_SPACING.EXACTLY
        elif art == "mindestens" and wert:
            pf.line_spacing, pf.line_spacing_rule = Pt(float(wert) * PT_JE_PX), WD_LINE_SPACING.AT_LEAST
        if f.get("seitenumbruch_vor"):
            pf.page_break_before = True
        if f.get("tabstopps"):
            from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
            art = {0: WD_TAB_ALIGNMENT.LEFT, 1: WD_TAB_ALIGNMENT.RIGHT, 2: WD_TAB_ALIGNMENT.CENTER, 3: WD_TAB_ALIGNMENT.DECIMAL}
            fuell = {".": WD_TAB_LEADER.DOTS, "-": WD_TAB_LEADER.DASHES, "_": WD_TAB_LEADER.LINES, "·": WD_TAB_LEADER.MIDDLE_DOT}.get(f.get("tabfuell", ""), WD_TAB_LEADER.SPACES)
            for stopp in f["tabstopps"]:
                kind = stopp[1] if len(stopp) > 1 and not isinstance(stopp[1], str) else 0
                pf.tab_stops.add_tab_stop(Pt(float(stopp[0]) * PT_JE_PX), art.get(int(kind), WD_TAB_ALIGNMENT.LEFT), fuell)
        if _farbe(f.get("hintergrund")):
            self._schattierung(para._p.get_or_add_pPr(), _farbe(f["hintergrund"]))
        if f.get("rahmen"):
            bdr = absatzrahmen_zu_xml(str(f["rahmen"]))
            if bdr is not None:
                ppr = para._p.get_or_add_pPr()
                E.einsetzen(ppr, [E.als_text(bdr)], "pPr")
        if f.get("gliederungsebene"):                                     # Gliederungsebene (Navigation, Inhaltsverzeichnis): ``w:outlineLvl`` (0 = Ebene 1)
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            ppr = para._p.get_or_add_pPr()
            if ppr.find(qn("w:outlineLvl")) is None:
                ol = OxmlElement("w:outlineLvl")
                ol.set(qn("w:val"), str(max(0, min(8, int(f["gliederungsebene"]) - 1))))
                ppr.insert_element_before(ol, "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr", "w:pPrChange")
        if f.get("richtung") == "rtl":                                    # Schreibrichtung von rechts nach links: ``w:bidi``
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            ppr = para._p.get_or_add_pPr()
            if ppr.find(qn("w:bidi")) is None:
                folge = tuple(ELEMENTFOLGE[ELEMENTFOLGE.index("w:bidi") + 1:])
                ppr.insert_element_before(OxmlElement("w:bidi"), *folge)
        if f.get("optionen"):                                              # Absatzoptionen (Umbruchregeln, Raster …) als die zugehörigen Elemente
            in_ppr(para._p.get_or_add_pPr(), optionen_aus_text(f["optionen"] if isinstance(f["optionen"], str) else ""))
        if f.get(E.ROH):
            E.einsetzen(para._p.get_or_add_pPr(), f[E.ROH], "pPr")

    # ---- Absätze ----
    _UMSCHLIESSER = {"kreis": "○", "quadrat": "□", "dreieck": "△", "raute": "◇"}

    def _umschlossen(self, para, text: str, f: dict) -> bool:
        """Umschlossene Zeichen (``umschlossen``: „Form|Vorlage“) als Feld ``EQ \\o\\ac(Form,Zeichen)``, wie Word sie schreibt; das Feldergebnis ist das Zeichen."""
        roh = f.get("umschlossen")
        form = str(roh).split("|")[0] if isinstance(roh, str) else ""
        if form not in self._UMSCHLIESSER or not text.strip():
            return False
        from xml.sax.saxutils import escape
        from docx.oxml import parse_xml
        W = E.W_NS
        text = escape(text)
        rpr_run = para.add_run("")
        self._zeichen(rpr_run, {k: v for k, v in f.items() if k not in ("link", "umschlossen")})
        rpr = rpr_run._r.find("{%s}rPr" % W)
        rpr_xml = E.als_text(rpr) if rpr is not None else ""
        para._p.remove(rpr_run._r)
        kopf = f'xmlns:w="{W}"'

        def lauf(inhalt: str):
            """Lauf mit den Eigenschaften und dem Inhalt als XML."""
            return parse_xml(f'<w:r {kopf}>{rpr_xml}{inhalt}</w:r>')
        anweisung = f' EQ \\o\\ac({self._UMSCHLIESSER[form]},{text}) '
        for inhalt in ('<w:fldChar w:fldCharType="begin"/>', f'<w:instrText xml:space="preserve">{anweisung}</w:instrText>', '<w:fldChar w:fldCharType="separate"/>',
                       f'<w:t xml:space="preserve">{text}</w:t>', '<w:fldChar w:fldCharType="end"/>'):
            para._p.append(lauf(inhalt))
        return True

    def _ruby(self, run, f: dict) -> None:
        """Phonetisches Leitzeichen (``ruby``: „Leittext|Ausrichtung|Abstand|Größe“) als ``w:ruby``: der Text des Laufs ist der Grundtext, der Leittext steht darüber."""
        roh = f.get("ruby")
        if not isinstance(roh, str) or roh.count("|") != 3:
            return
        import copy
        from xml.sax.saxutils import escape
        from docx.oxml import parse_xml
        leit, ausr, abstand, groesse = roh.split("|")
        try:
            abstand_pt, groesse_pt = float(abstand), float(groesse)
        except ValueError:
            return
        W = E.W_NS
        grund_pt = float(f.get("groesse_pt") or 11.0)
        ausrichtung = {"zentriert": "center", "links": "left", "rechts": "right"}.get(ausr, "center")
        ruby = parse_xml(
            f'<w:ruby xmlns:w="{W}"><w:rubyPr><w:rubyAlign w:val="{ausrichtung}"/><w:hps w:val="{round(groesse_pt * 2)}"/>'
            f'<w:hpsRaise w:val="{round((grund_pt * 0.8 + abstand_pt) * 2)}"/><w:hpsBaseText w:val="{round(grund_pt * 2)}"/><w:lid w:val="ja-JP"/></w:rubyPr>'
            f'<w:rt><w:r><w:rPr><w:sz w:val="{round(groesse_pt * 2)}"/></w:rPr><w:t xml:space="preserve">{escape(leit)}</w:t></w:r></w:rt><w:rubyBase/></w:ruby>')
        ruby.find(f"{{{W}}}rubyBase").append(copy.deepcopy(run._r))
        for kind in list(run._r):
            run._r.remove(kind)
        run._r.append(ruby)

    def _lauf(self, para, x: Lauf, a: Absatz) -> None:
        """Lauf mit Text, Noten, Kommentaren und Ankern schreiben."""
        f = wirksames_zeichenformat(self.dok, a, x.format)
        marke, kommentar, anker = f.pop("note", None), f.pop("kommentar", None), f.pop("anker", None)
        aenderung, autor, datum = f.pop("aenderung", None), f.pop("autor", None), f.pop("datum", None)
        f.pop("feld", None)                                           # das Feld umschließt ``absatz`` selbst
        f.pop("docx_sdt", None)                                       # das Inhaltssteuerelement umschließt ``absatz`` selbst
        umbruch = f.pop("umbruch", None)
        if umbruch in ("seite", "spalte") and not x.text.replace(" ", "").replace("\n", "").replace(" ", ""):   # Seiten-/Spaltenumbruch mitten im Absatz: ein eigener Lauf mit ``w:br``
            from docx.enum.text import WD_BREAK
            run = para.add_run()
            run.add_break(WD_BREAK.PAGE if umbruch == "seite" else WD_BREAK.COLUMN)
            self._zeichen(run, {k: v for k, v in f.items() if k != "link"})
            return
        if marke:
            self._notenreferenz(para, str(marke), f)
            return
        text = x.text.replace(" ", "\n").replace("￼", "")
        if not text:
            return
        ziel = f.get("link")
        self._marken(para, anker)
        if self._umschlossen(para, text, f):
            return
        run = para.add_run(text)
        self._zeichen(run, {k: v for k, v in f.items() if k != "link"})
        self._ruby(run, f)
        if kommentar is not None:
            self.kommentar_laeufe.setdefault(int(kommentar), []).append(run)
        aussen = run._r
        if aenderung in ("ins", "del"):
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            self.aend_zaehler += 1
            huelle = OxmlElement(f"w:{aenderung}")
            huelle.set(qn("w:id"), str(self.aend_zaehler))
            huelle.set(qn("w:author"), str(autor or "Lunivo Writer"))
            if isinstance(datum, str) and re.match(r"\d{4}-\d{2}-\d{2}T", datum):
                huelle.set(qn("w:date"), datum)
            if aenderung == "del":
                for t_ in run._r.findall(qn("w:t")):
                    t_.tag = qn("w:delText")
            run._r.addprevious(huelle)
            huelle.append(run._r)
            aussen = huelle
        if ziel:
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            from docx.opc.constants import RELATIONSHIP_TYPE as RT
            hl = OxmlElement("w:hyperlink")
            if str(ziel).startswith("#"):
                hl.set(qn("w:anchor"), _markenname(str(ziel)[1:]))
            else:
                hl.set(qn("r:id"), self.d.part.relate_to(str(ziel), RT.HYPERLINK, is_external=True))
            aussen.addprevious(hl)
            hl.append(aussen)

    def _marken(self, para, namen) -> None:
        """Textmarken öffnen und schließen, damit genau die Läufe von ``namen`` in ihnen stehen."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        gewuenscht = {_markenname(n) for n in (namen or ())} - self.marken_fertig
        for name in [n for n in self.marken_offen if n not in gewuenscht]:
            self._marke_ende(para, name)
        for name in sorted(gewuenscht - set(self.marken_offen)):
            self.marken_zaehler += 1
            start = OxmlElement("w:bookmarkStart")
            start.set(qn("w:id"), str(self.marken_zaehler))
            start.set(qn("w:name"), name)
            para._p.append(start)
            self.marken_offen[name] = self.marken_zaehler

    def _marke_ende(self, para, name: str) -> None:
        """Ende einer Textmarke setzen."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        ende = OxmlElement("w:bookmarkEnd")
        ende.set(qn("w:id"), str(self.marken_offen.pop(name)))
        para._p.append(ende)
        self.marken_fertig.add(name)

    def _feld(self, para, anweisung: str, laeufe: list, a: Absatz) -> None:
        """Ein Feld: Anfang, Anweisung, Trenner, das Ergebnis (die Läufe des Modells) und Ende."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn

        def zeichen(art: str) -> None:
            """Feldzeichen (Anfang, Trenner, Ende) schreiben."""
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), art)
            para.add_run()._r.append(e)

        zeichen("begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = f" {anweisung} "
        para.add_run()._r.append(instr)
        zeichen("separate")
        for x in laeufe:
            self._lauf(para, x, a)
        zeichen("end")

    def _initiale_schreiben(self, container, a: Absatz, ini: dict) -> Absatz:
        """Die Initiale wie in Word: ein eigener Absatz mit ``w:framePr w:dropCap`` und dem großen Buchstaben, danach der Absatz mit dem Rest des
        Textes. → der Absatz ohne den ersten Buchstaben (Initiale entfernt)."""
        from dataclasses import replace
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        erste = a.inhalte[0]
        zeilen = max(2, min(10, int(ini.get("zeilen") or INITIALE_ZEILEN)))
        kappe = container.add_paragraph()
        ppr = kappe._p.get_or_add_pPr()
        rahmen = OxmlElement("w:framePr")
        rahmen.set(qn("w:dropCap"), "margin" if ini.get("art") == "rand" else "drop")
        rahmen.set(qn("w:lines"), str(zeilen))
        rahmen.set(qn("w:wrap"), "around")
        rahmen.set(qn("w:vAnchor"), "text")
        rahmen.set(qn("w:hAnchor"), "text")
        abstand = round(float(ini.get("abstand_mm") or 0.0) / MM_JE_ZOLL * TWIP_JE_ZOLL)
        if abstand > 0:
            rahmen.set(qn("w:hSpace"), str(abstand))
        ppr.append(rahmen)
        kappe.paragraph_format.space_before = kappe.paragraph_format.space_after = Pt(0)
        E.ordnen(ppr, "pPr")
        grund = float(erste.format.get("groesse_pt") or self.dok.standardformat.get("groesse_pt") or INITIALE_GRUNDGROESSE_PT)
        fmt = dict(erste.format, groesse_pt=grund * zeilen * INITIALE_FAKTOR)
        if ini.get("schrift"):
            fmt["schrift"] = ini["schrift"]
        self._lauf(kappe, replace(erste, text=erste.text[0], format=fmt), a)
        rest = [replace(erste, text=erste.text[1:])] if erste.text[1:] else []
        return replace(a, inhalte=rest + list(a.inhalte[1:]), format={k: v for k, v in a.format.items() if k != "initiale"})

    def absatz(self, container, a: Absatz) -> None:
        """Absatz im Container schreiben."""
        ini = a.format.get("initiale")
        if isinstance(ini, dict) and a.inhalte and isinstance(a.inhalte[0], Lauf) and a.inhalte[0].text and not a.inhalte[0].text[0].isspace():
            a = self._initiale_schreiben(container, a, ini)
        para = container.add_paragraph()
        f = a.format
        vorlage = f.get("vorlage")
        if vorlage and vorlage != "Standard":
            para.style = self.d.styles[_STIL[vorlage]] if vorlage in _STIL else self.d.styles[self._eigener_stil(vorlage)]
        self._absatzformat(para, wirksames_absatzformat(self.dok, a))
        if a.liste_id is not None and a.liste_id in self.dok.listen:
            num = self._num(a.liste_id, f.get("liste_start"))
            ppr = para._p.get_or_add_pPr()
            numpr = ppr.get_or_add_numPr()
            numpr.get_or_add_ilvl().val = max(0, min(8, a.ebene))
            numpr.get_or_add_numId().val = num
            para.paragraph_format.left_indent = None                    # Einzug und Hängen kommen aus der Liste
            para.paragraph_format.first_line_indent = None
        if a.zeichenformat.get(E.ROH):                                   # erhaltene Eigenschaften der Absatzmarke
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            ppr = para._p.get_or_add_pPr()
            rpr = ppr.find(qn("w:rPr"))
            if rpr is None:
                rpr = OxmlElement("w:rPr")
                ppr.append(rpr)
            E.einsetzen(rpr, a.zeichenformat[E.ROH], "rPr")
            E.ordnen(ppr, "pPr")
        inhalte = a.inhalte
        i = 0
        while i < len(inhalte):
            gruppe = self._sdt_gruppe(inhalte[i])
            if gruppe is None:
                self._inhalte_schreiben(para, inhalte[i:i + 1], a)
                i += 1
                continue
            j = i
            while j < len(inhalte) and self._sdt_gruppe(inhalte[j]) == gruppe:
                j += 1
            vorher = list(para._p)
            self._inhalte_schreiben(para, inhalte[i:j], a)
            self._sdt_umhuellen(para._p, vorher, inhalte[i].format["docx_sdt"])
            i = j
        for name in list(self.marken_offen):
            self._marke_ende(para, name)
        for o in self.frei_nach_anker.get(a.id, ()):
            self._frei(para, o)
        if f.get("frei"):
            absatz_freigeben(para._p, a.id)

    @staticmethod
    def _sdt_gruppe(x):
        """Die Gruppe des Inhaltssteuerelements, in dem der Lauf oder das Objekt steht (``None``: in keinem)."""
        sdt = (x.format or {}).get("docx_sdt")
        return sdt.get("gruppe") if isinstance(sdt, dict) else None

    def _inhalte_schreiben(self, para, inhalte: list, a: Absatz) -> None:
        """Läufe, Objekte und Felder eines Stücks des Absatzes."""
        i = 0
        while i < len(inhalte):
            x = inhalte[i]
            if isinstance(x, InlineObjekt):
                self._bild(para, x)
                i += 1
                continue
            feld = wirksames_zeichenformat(self.dok, a, x.format).get("feld")
            if not feld:
                self._lauf(para, x, a)
                i += 1
                continue
            j = i
            while j < len(inhalte) and isinstance(inhalte[j], Lauf) and wirksames_zeichenformat(self.dok, a, inhalte[j].format).get("feld") == feld:
                j += 1
            self._feld(para, str(feld), inhalte[i:j], a)
            i = j

    @staticmethod
    def _sdt_umhuellen(eltern, vorher: list, marke: dict) -> None:
        """Alles, was seit ``vorher`` in ``eltern`` hinzugekommen ist, in ein ``w:sdt`` mit den erhaltenen Angaben (``w:sdtPr``, ggf. ``w:sdtEndPr``) setzen."""
        from docx.oxml import OxmlElement, parse_xml
        neu = [k for k in eltern if k not in vorher and isinstance(k.tag, str) and not k.tag.endswith("}sectPr")]
        if not neu:
            return
        sdt = OxmlElement("w:sdt")
        if marke.get("pr"):
            sdt.append(parse_xml(marke["pr"]))
        if marke.get("ende"):
            sdt.append(parse_xml(marke["ende"]))
        inhalt = OxmlElement("w:sdtContent")
        sdt.append(inhalt)
        neu[0].addprevious(sdt)
        for k in neu:
            inhalt.append(k)
