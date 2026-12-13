"""DOCX-Schreiber, Teil Seite: Seiteneinrichtung je Abschnitt, Bilder in Kopf- und Fußzeile, Seitenrahmen, Zeilennummern und
Seitenzahlformat, dokumentweite Einstellungen, Wasserzeichen, Spalten, Abschnittsende und der Text der Kopf- und Fußzeilen."""
from __future__ import annotations

import re

from core.dokument.abschnitte import HeaderFooter, PageSettings
from core.objekte.bilder.modell import format_erkennen, FORMATE
from core.dokument.kopf_fusszeilen import tabstopp_marken
import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from filter.docx.docx_schreiber_hilfen import EMU_JE_PX, _ABSCHNITT_BEGINN, _RASTER, _SETTINGS_DANACH, _TEXTRICHTUNG, _ZAHLENART, _farbe
from filter.docx.docx_rahmen import kopflinie_in_absatz
from filter.docx.docx_rahmen import seitenrahmen_einstellungen, seitenrahmen_zu_xml
from filter.docx.docx_tabstopp import tabstopp_schreiben
from filter.docx.docx_wasserzeichen import wasserzeichen_zu_xml, ist_wasserzeichen
import filter.docx.docx_genko as GK


class SchreiberSeite:
    """Schreibt Seiteneinrichtung sowie Kopf- und Fußzeilen in ein DOCX."""
    def seite_einrichten(self, s, p: PageSettings, beginn: str, k: int, vorher: PageSettings | None) -> None:
        """Seiteneinrichtung des Abschnitts ``k`` (``s``: ``Section``); Kopf- und Fußzeilen, die denen des Abschnitts davor gleichen, bleiben mit ihnen verknüpft."""
        from docx.enum.section import WD_ORIENT, WD_SECTION
        from docx.shared import Mm
        s.page_width, s.page_height = Mm(p.width_mm), Mm(p.height_mm)
        s.orientation = WD_ORIENT.LANDSCAPE if p.landscape else WD_ORIENT.PORTRAIT
        s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = Mm(p.margin_top_mm), Mm(p.margin_bottom_mm), Mm(p.margin_left_mm), Mm(p.margin_right_mm)
        s.header_distance, s.footer_distance = Mm(p.kopf_abstand_mm), Mm(p.fuss_abstand_mm)
        if k > 0:
            s.start_type = getattr(WD_SECTION, _ABSCHNITT_BEGINN.get(beginn, "NEW_PAGE"))
        self._spalten(s, p)
        self._seitenschmuck(s, p)
        GK.schreiben(s._sectPr, p, k, self.d.settings.element, self.d.styles.element)     # Genko: Dokumentraster und Angaben (nach den erhaltenen Eigenschaften)
        self._textrichtung(s._sectPr, p)
        E.ordnen(s._sectPr, "sectPr")
        self._seitenzaehlung(s, p)
        if k == 0:
            self._dokumentweit(p)
        paare = [(s.header, p.header, vorher.header if vorher else None), (s.footer, p.footer, vorher.footer if vorher else None)]
        if p.diff_first:
            s.different_first_page_header_footer = True
            paare += [(s.first_page_header, p.first_header, vorher.first_header if vorher and vorher.diff_first else None),
                      (s.first_page_footer, p.first_footer, vorher.first_footer if vorher and vorher.diff_first else None)]
        if p.diff_even:
            paare += [(s.even_page_header, p.even_header, vorher.even_header if vorher and vorher.diff_even else None),
                      (s.even_page_footer, p.even_footer, vorher.even_footer if vorher and vorher.diff_even else None)]
        for teil, hf, davor in paare:
            self.kopf_fuss(teil, hf, davor)
        self._seitenbilder(s, p, k, vorher)
        self._wasserzeichen(s, p, k)

    def _seitenbilder(self, s, p: PageSettings, k: int, vorher: PageSettings | None) -> None:
        """Bilder der Kopf- und Fußzeilen (``PageSettings.bilder``) als verankerte Bilder in den Kopf- und Fußteilen des Abschnitts; gleichen sie denen des
        Abschnitts davor und ist der Teil verknüpft, gelten die davor."""
        import io
        from docx.oxml import parse_xml
        teile = {"kopf": s.header, "fuss": s.footer, "kopf1": s.first_page_header if p.diff_first else None, "fuss1": s.first_page_footer if p.diff_first else None,
                 "kopf2": s.even_page_header if p.diff_even else None, "fuss2": s.even_page_footer if p.diff_even else None}
        for ort, teil in teile.items():
            eigene = [a for a in p.bilder if isinstance(a, dict) and a.get("ort") == ort]
            davor = [a for a in (vorher.bilder if vorher else []) if isinstance(a, dict) and a.get("ort") == ort]
            if teil is None or not eigene or (k > 0 and eigene == davor and teil.is_linked_to_previous):
                continue
            teil.is_linked_to_previous = False
            for a in eigene:
                roh = self.dok.ressourcen.get(str(a.get("ressource", ""))) or (bytes(a["bild"]) if isinstance(a.get("bild"), (bytes, bytearray)) else None)
                fmt = format_erkennen(roh) if roh else None
                if not roh or fmt not in FORMATE:
                    self.report.warn("Ein Bild in der Kopf- oder Fußzeile war nicht lesbar und fehlt in der DOCX-Datei.")
                    continue
                if fmt in _RASTER:
                    rid, _bild = teil.part.get_or_add_image(io.BytesIO(roh))
                else:
                    from docx.opc.packuri import PackURI
                    from docx.opc.part import Part
                    self.bilder += 1
                    endung, medientyp = FORMATE[fmt]
                    rid = teil.part.relate_to(Part(PackURI(f"/word/media/lunivo{self.bilder}.{endung}"), medientyp, roh, self.d.part.package),
                                              "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
                    if fmt in ("svg", "webp"):
                        self.report.warn(f"Ein Bild im Format {fmt.upper()} wurde unverändert in die DOCX-Datei geschrieben; ältere Word-Versionen zeigen es eventuell nicht an.")
                self.bilder += 1
                cx, cy = int(float(a.get("b", 0)) * EMU_JE_PX), int(float(a.get("h", 0)) * EMU_JE_PX)
                bezug_h = {"seite": "page", "rand": "margin", "spalte": "column"}.get(a.get("bh"), "page")
                bezug_v = {"seite": "page", "rand": "margin"}.get(a.get("bv"), "page")

                def lage(ausr: str, versatz, erlaubt: tuple) -> str:
                    """Lage als Ausrichtung oder Versatz."""
                    return f"<wp:align>{ausr}</wp:align>" if ausr in erlaubt else f"<wp:posOffset>{int(float(versatz or 0) * EMU_JE_PX)}</wp:posOffset>"
                alt = str(a.get("alt", "")).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
                lauf = parse_xml(
                    '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
                    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
                    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing>'
                    f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="251658240" behindDoc="{1 if a.get("hinter") else 0}" locked="0" '
                    'layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/>'
                    f'<wp:positionH relativeFrom="{bezug_h}">{lage(a.get("ah") or "", a.get("xh"), ("left", "center", "right", "inside", "outside"))}</wp:positionH>'
                    f'<wp:positionV relativeFrom="{bezug_v}">{lage(a.get("av") or "", a.get("yv"), ("top", "center", "bottom"))}</wp:positionV>'
                    f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
                    f'<wp:docPr id="{self.bilder}" name="Bild {self.bilder}" descr="{alt}"/><wp:cNvGraphicFramePr/>'
                    '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                    f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{self.bilder}" name="Bild {self.bilder}"/><pic:cNvPicPr/></pic:nvPicPr>'
                    f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                    f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
                    '</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>')
                teil.paragraphs[0]._p.append(lauf)

    def _seitenschmuck(self, s, p: PageSettings) -> None:
        """Seitenrahmen (``w:pgBorders`` samt Einstellungen des Dokuments) und die erhaltenen Eigenschaften des Abschnitts."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        sp = s._sectPr
        for alt in sp.findall(qn("w:pgBorders")):
            sp.remove(alt)
        if p.border:
            pb = seitenrahmen_zu_xml(p.border)
            if pb is not None:
                sp.append(pb)
                st = self.d.settings.element
                for name, an in seitenrahmen_einstellungen(p.border).items():
                    for alt in st.findall(qn(f"w:{name}")):
                        st.remove(alt)
                    if an:
                        st.insert_element_before(OxmlElement(f"w:{name}"), *_SETTINGS_DANACH)
        E.einsetzen(sp, p.docx_roh, "sectPr")
        E.ordnen(sp, "sectPr")

    def _seitenzaehlung(self, s, p: PageSettings) -> None:
        """Zeilennummern (``w:lnNumType``) und Seitenzahlformat (``w:pgNumType``) des Abschnitts; die Kapitelnummer vor der Seitenzahl kennt DOCX hier nicht."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        sp = s._sectPr
        for name in ("w:lnNumType", "w:pgNumType"):
            for alt in sp.findall(qn(name)):
                sp.remove(alt)
        if p.zeilennummern:
            ln = OxmlElement("w:lnNumType")
            ln.set(qn("w:countBy"), str(max(1, int(p.zeilennummern_intervall))))
            if int(p.zeilennummern_start) > 1:
                ln.set(qn("w:start"), str(int(p.zeilennummern_start) - 1))                     # Word zählt den Startwert ab 0
            if p.zeilennummern_abstand_mm > 0:
                ln.set(qn("w:distance"), str(round(p.zeilennummern_abstand_mm * 1440 / 25.4)))  # Twips; ohne Angabe: automatisch
            ln.set(qn("w:restart"), {"seite": "newPage", "abschnitt": "newSection"}.get(p.zeilennummern_neu, "continuous"))
            sp.append(ln)
            if p.zeilennummern_leere_verstecken:
                self.report.warn("„Zeilennummern für leere Zeilen verstecken“ wird in der DOCX-Datei nicht gespeichert.")
        if p.seiten_format != "dezimal" or p.seiten_start:
            pg = OxmlElement("w:pgNumType")
            if p.seiten_format != "dezimal":
                pg.set(qn("w:fmt"), _ZAHLENART.get(p.seiten_format, "decimal"))
            if p.seiten_start:
                pg.set(qn("w:start"), str(int(p.seiten_start)))
            sp.append(pg)
        if p.kapitel_ebene:
            self.report.warn("Die Kapitelnummer vor der Seitenzahl wird in der DOCX-Datei nicht gespeichert.")
        E.ordnen(sp, "sectPr")

    def _dokumentweit(self, p: PageSettings) -> None:
        """Einstellungen, die in DOCX für das ganze Dokument gelten (Seitenfarbe, Silbentrennung, gerade/ungerade Kopfzeilen); sie kommen vom ersten Abschnitt."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        st = self.d.settings.element
        for alt in self.d.element.findall(qn("w:background")):
            self.d.element.remove(alt)
        for name in ("w:displayBackgroundShape", "w:autoHyphenation"):
            for alt in st.findall(qn(name)):
                st.remove(alt)
        if p.color:
            hg = OxmlElement("w:background")
            hg.set(qn("w:color"), p.color.lstrip("#").upper())
            self.d.element.insert(0, hg)
            st.insert_element_before(OxmlElement("w:displayBackgroundShape"), *_SETTINGS_DANACH)
        if p.silbentrennung:
            st.insert_element_before(OxmlElement("w:autoHyphenation"), *_SETTINGS_DANACH)
        self.d.settings.odd_and_even_pages_header_footer = bool(p.diff_even)

    def _wasserzeichen(self, s, p: PageSettings, k: int) -> None:
        """Wasserzeichen mit Text als VML-Textform in der Kopfzeile (und der Kopfzeile der ersten Seite); Bild-Wasserzeichen bleiben außen vor und werden gemeldet."""
        w = p.watermark
        if not w or not (w.get("text") or "").strip():
            if w and w.get("bild"):
                self.report.warn("Ein Bild-Wasserzeichen wird in der DOCX-Datei nicht gespeichert.")
            return
        for teil in [s.header] + ([s.first_page_header] if p.diff_first else []):
            if teil.is_linked_to_previous and k > 0:
                continue                                                   # die Kopfzeile des Abschnitts davor gilt auch hier
            teil.is_linked_to_previous = False
            para = teil.paragraphs[0]
            if any(ist_wasserzeichen(x) for x in para._p.iter("{" + E.W_NS + "}pict")):
                continue
            self.wz_zaehler += 1
            lauf = wasserzeichen_zu_xml(w, self.wz_zaehler)
            if lauf is not None:
                para._p.append(lauf)

    @staticmethod
    def _textrichtung(sectpr, p: PageSettings) -> None:
        """Textrichtung des Fließtexts als ``w:textDirection`` (waagerecht: ohne Angabe)."""
        for alt in sectpr.findall(qn("w:textDirection")):
            sectpr.remove(alt)
        wert = _TEXTRICHTUNG.get(p.textrichtung)
        if wert:
            e = OxmlElement("w:textDirection")
            e.set(qn("w:val"), wert)
            sectpr.append(e)

    @staticmethod
    def _spalten(s, p: PageSettings) -> None:
        """Textspalten als ``w:cols`` (gleich breit oder mit eigenen Breiten)."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        sp = s._sectPr
        for alt in sp.findall(qn("w:cols")):
            sp.remove(alt)
        if int(p.spalten or 1) <= 1:
            return
        cols = OxmlElement("w:cols")
        cols.set(qn("w:num"), str(int(p.spalten)))
        cols.set(qn("w:space"), str(round(float(p.spalten_abstand_mm) * 1440 / 25.4)))
        if p.spalten_linie:
            cols.set(qn("w:sep"), "1")
        if p.spalten_raster_mm:
            cols.set(qn("w:equalWidth"), "0")
            for breite, abstand in p.spalten_raster_mm:
                c = OxmlElement("w:col")
                c.set(qn("w:w"), str(round(float(breite) * 1440 / 25.4)))
                c.set(qn("w:space"), str(round(float(abstand) * 1440 / 25.4)))
                cols.append(c)
        sp.insert_element_before(cols, "w:formProt", "w:vAlign", "w:noEndnote", "w:titlePg", "w:textDirection", "w:bidi", "w:rtlGutter", "w:docGrid",
                                 "w:printerSettings", "w:sectPrChange")

    def _abschnittsende(self, ab, k: int, vorher: PageSettings | None) -> None:
        """Der Abschnitt ``k`` endet: seine Einrichtung kommt als ``w:sectPr`` in den letzten Absatz."""
        from docx.oxml import OxmlElement
        from docx.section import Section
        d = self.d
        kinder = [e for e in d.element.body if not e.tag.endswith("}sectPr")]
        letzte = d.paragraphs[-1] if kinder and kinder[-1].tag.endswith("}p") else d.add_paragraph()
        sectpr = OxmlElement("w:sectPr")
        letzte._p.get_or_add_pPr().insert_element_before(sectpr, "w:pPrChange")
        self.seite_einrichten(Section(sectpr, d.part), ab.seite, ab.beginn, k, vorher)

    def kopf_fuss(self, teil, hf: HeaderFooter, davor: HeaderFooter | None = None) -> None:
        """Kopf- oder Fußzeile schreiben."""
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        if not hf.hat_inhalt():
            if davor is not None and davor.hat_inhalt():
                teil.is_linked_to_previous = False                     # die eigene Zeile des Abschnitts bleibt leer
            return
        if davor is not None and hf == davor:
            return                                                     # gleich wie davor: verknüpft lassen
        teil.is_linked_to_previous = False
        ausr = {"left": WD_ALIGN_PARAGRAPH.LEFT, "center": WD_ALIGN_PARAGRAPH.CENTER, "right": WD_ALIGN_PARAGRAPH.RIGHT, "justify": WD_ALIGN_PARAGRAPH.JUSTIFY}.get(hf.align, WD_ALIGN_PARAGRAPH.CENTER)
        if tabstopp_marken(hf.text):
            ausr = WD_ALIGN_PARAGRAPH.LEFT                             # Ausrichtungstabstopps stehen in linksbündigen Zeilen
        para = teil.paragraphs[0]
        para.alignment = ausr
        for text, fmt in hf.laeufe():
            for k, stueck in enumerate(text.split("\n")):
                if k:
                    para = teil.add_paragraph()
                    para.alignment = ausr
                for tok in re.split(r"(\{PAGE\}|\{PAGES\}|\{PTAB:[^{}]*\})", stueck):
                    if tabstopp_marken(tok):
                        tabstopp_schreiben(para, tok)
                    elif tok in ("{PAGE}", "{PAGES}"):
                        feld = OxmlElement("w:fldSimple")
                        feld.set(qn("w:instr"), "PAGE" if tok == "{PAGE}" else "NUMPAGES")
                        lauf = OxmlElement("w:r")
                        t = OxmlElement("w:t")
                        t.text = "1"
                        lauf.append(t)
                        feld.append(lauf)
                        para._p.append(feld)
                    elif tok:
                        run = para.add_run(tok)
                        self._kopf_format(run, fmt or {})
        kopflinie_in_absatz(para, hf.linie, hf.linie_farbe)

    @staticmethod
    def _kopf_format(run, fmt: dict) -> None:
        """Zeichenformat auf den Lauf der Kopfzeile anwenden."""
        from docx.shared import Pt, RGBColor
        if fmt.get("family"):
            run.font.name = fmt["family"]
        if fmt.get("size_pt"):
            run.font.size = Pt(float(fmt["size_pt"]))
        for name, ziel in (("bold", "bold"), ("italic", "italic"), ("underline", "underline")):
            if fmt.get(name):
                setattr(run.font, ziel, True)
        if _farbe(fmt.get("color")):
            run.font.color.rgb = RGBColor.from_string(_farbe(fmt["color"]))
