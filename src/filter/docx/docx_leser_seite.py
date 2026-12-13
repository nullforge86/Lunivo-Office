"""DOCX-Leser, Teil Seite: Seiteneinrichtung je Abschnitt (Größe, Ränder, Spalten, Seitenfarbe, Zeilennummern, Seitenzahlformat,
Seitenrahmen), Text und Bilder der Kopf- und Fußzeilen und das Wasserzeichen."""
from __future__ import annotations

import re

from core.dokument.abschnitte import HeaderFooter, PageSettings
import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from filter.docx.docx_rahmen import kopflinie_aus_ppr
from filter.docx.docx_leser_hilfen import _ABSCHNITT_ART, _NS, _TEXTRICHTUNG, _W, _ZAHLENART, _Nicht, _name, _ppr_dict, _val, _zahl
from filter.docx.docx_rahmen import seitenrahmen_aus_xml
from filter.docx.docx_tabstopp import tabstopp_lesen
from filter.docx.docx_wasserzeichen import wasserzeichen_aus_xml, ist_wasserzeichen
import filter.docx.docx_genko as GK


class LeserSeite:
    """Liest Seiteneinrichtung sowie Kopf- und Fußzeilen aus einem DOCX."""
    def _text_hf(self, teil, vorher: HeaderFooter | None = None, ort: str = "") -> HeaderFooter:
        """Kopf- oder Fußzeile als Text; verknüpfte übernehmen die vorige."""
        if teil.is_linked_to_previous:
            return vorher.kopie() if vorher is not None else HeaderFooter()          # verknüpft: dieselbe Zeile wie im Abschnitt davor
        self._bezugsteil = teil.part
        try:
            return self._text_hf_lesen(teil, ort)
        except _Nicht as ex:                                          # Tabelle, Objekt oder fremdes Feld: der Text der Zeile bleibt, der Rest entfällt (gemeldet)
            self.report.warn(f"Eine Kopf- oder Fußzeile enthielt etwas, das Lunivo nicht abbilden kann ({ex}); nur ihr Text wurde übernommen.")
            zeilen = ["".join(t.text or "" for t in p.iter(_W + "t")) for p in teil._element.iter(_W + "p")]
            text = "\n".join(zeilen).strip("\n")
            return HeaderFooter(text, "center") if text else HeaderFooter()
        finally:
            self._bezugsteil = self.d.part

    def _text_hf_lesen(self, teil, ort: str) -> HeaderFooter:
        """Zeilen der Kopf- oder Fußzeile einlesen."""
        zeilen: list[str] = []
        ausr = "center"
        fmt: dict = {}
        erste = True
        linie, linie_farbe = "", ""
        for kind in teil._element:
            n = _name(kind)
            if n != "p":
                raise _Nicht("Kopf-/Fußzeile mit Tabelle oder Objekt")
            text, feld = "", None
            ppr = kind.find(_W + "pPr")
            if not linie:
                linie, linie_farbe = kopflinie_aus_ppr(ppr)
            stil_id = _val(ppr.find(_W + "pStyle")) if ppr is not None else None
            if erste:
                j = _ppr_dict(ppr).get("ausrichtung")
                ausr = {"mitte": "center", "rechts": "right", "block": "justify", "links": "left"}.get(j or "", "center") if j else "left"
            for r in kind.iter(_W + "r", _W + "fldSimple"):
                if _name(r) == "fldSimple":
                    anw = (r.get(_W + "instr") or "").split()
                    text += {"PAGE": "{PAGE}", "NUMPAGES": "{PAGES}"}.get(anw[0] if anw else "", None) or self._raise("Feld in Kopf-/Fußzeile")
                    continue
                if r.getparent() is not None and _name(r.getparent()) == "fldSimple":
                    continue
                for k in r:
                    kn = _name(k)
                    if kn == "t":
                        if feld is None:
                            text += k.text or ""
                    elif kn == "tab":
                        text += "\t"
                    elif kn == "ptab":
                        text += tabstopp_lesen(k)
                    elif kn == "fldChar":
                        t = _val(k, "fldCharType")
                        if t == "begin":
                            feld = ""
                        elif t == "end":
                            anw = (feld or "").split()
                            text += {"PAGE": "{PAGE}", "NUMPAGES": "{PAGES}"}.get(anw[0] if anw else "", None) or self._raise("Feld in Kopf-/Fußzeile")
                            feld = None
                    elif kn == "instrText":
                        feld = (feld or "") + (k.text or "")
                    elif kn == "drawing" and ort:
                        self._hf_bild(k, ort, ausr)
                    elif kn == "pict" and ist_wasserzeichen(k):
                        self.wasserzeichen = wasserzeichen_aus_xml(k) or self._raise("Wasserzeichen")
                    elif kn not in ("rPr", "lastRenderedPageBreak"):
                        raise _Nicht(f"Kopf-/Fußzeileninhalt {kn}")
                if erste and not fmt and (text.strip("{}PAGES") or True):
                    pass
            if erste:
                rpr = kind.find(f"{_W}r/{_W}rPr")
                z = self._zeichenformat(stil_id, None, rpr)
                fmt = {k: v for k, v in (("family", z.get("schrift")), ("size_pt", z.get("groesse_pt")), ("bold", z.get("fett")), ("italic", z.get("kursiv")),
                                         ("underline", z.get("unterstrichen")), ("color", z.get("farbe"))) if v}
            zeilen.append(text)
            erste = False
        text = "\n".join(zeilen).strip("\n")
        if text:
            return HeaderFooter(text, ausr, fmt, [], linie, linie_farbe)
        return HeaderFooter(linie=linie, linie_farbe=linie_farbe)

    @staticmethod
    def _verknuepft(s, ort: str) -> bool:
        """Gilt der Kopf-/Fußteil ``ort`` des Abschnitts als verknüpft (dann gelten die Bilder des Abschnitts davor)?"""
        teil = {"kopf": s.header, "fuss": s.footer, "kopf1": s.first_page_header, "fuss1": s.first_page_footer,
                "kopf2": s.even_page_header, "fuss2": s.even_page_footer}.get(ort)
        return teil is not None and teil.is_linked_to_previous

    def _hf_bild(self, drawing, ort: str, ausrichtung: str) -> None:
        """Ein Bild in einer Kopf- oder Fußzeile als Seitenbild (``PageSettings.bilder``): im Text steht es oben bzw. unten am Rand der Zeile, verankert mit seiner Lage."""
        wp = "{" + _NS["wp"] + "}"
        inline = drawing.find(wp + "inline")
        anker = drawing.find(wp + "anchor")
        huelle = inline if inline is not None else anker
        if huelle is None:
            raise _Nicht("Objekt in Kopf-/Fußzeile")
        bild = self._objekt(drawing, huelle)
        if bild.art != "bild":
            raise _Nicht(f"{bild.art} in Kopf-/Fußzeile")
        a = {"ort": ort, "ressource": bild.ressource, "b": bild.breite, "h": bild.hoehe, "alt": bild.alt_text, "hinter": False}
        if anker is not None:
            h, v = anker.find(wp + "positionH"), anker.find(wp + "positionV")
            if h is None or v is None:
                raise _Nicht("Lage des Bildes in Kopf-/Fußzeile")
            a["bh"] = {"page": "seite", "margin": "rand", "column": "rand"}.get(h.get("relativeFrom"), "seite")
            a["bv"] = {"page": "seite", "margin": "rand", "paragraph": "seite", "line": "seite"}.get(v.get("relativeFrom"), "seite")
            for pos, (schl_a, schl_x), erlaubt in ((h, ("ah", "xh"), ("left", "center", "right", "inside", "outside")), (v, ("av", "yv"), ("top", "center", "bottom"))):
                al, off = pos.find(wp + "align"), pos.find(wp + "posOffset")
                if al is not None and (al.text or "") in erlaubt:
                    a[schl_a], a[schl_x] = al.text, 0.0
                else:
                    a[schl_a], a[schl_x] = "", float(off.text or 0) / 9525.0 if off is not None else 0.0
            a["hinter"] = anker.get("behindDoc") in ("1", "true")
        else:                                                      # im Text der Zeile: am Seitenrand der Zeile, so ausgerichtet wie der Absatz
            a.update({"bh": "rand", "bv": "seite", "xh": 0.0, "ah": {"right": "right", "center": "center"}.get(ausrichtung, "left"),
                      "yv": 0.0, "av": "", "zeile": True})
        self.hf_bilder.append(a)

    @staticmethod
    def _raise(grund: str):
        """Fehler auslösen, der das Element als nicht lesbar markiert."""
        raise _Nicht(grund)

    def seite(self, index: int, vorher: PageSettings | None = None) -> tuple[PageSettings, str]:
        """Seiteneinrichtung und Beginn des Abschnitts ``index`` (``w:sectPr`` in Dokumentreihenfolge)."""
        d = self.d
        s = d.sections[index]
        sp = s._sectPr
        cols = sp.find(_W + "cols")
        gerade = d.settings.element.find(_W + "evenAndOddHeaders") is not None
        art = _val(sp.find(_W + "type")) or "nextPage"
        if art not in _ABSCHNITT_ART:
            self.report.warn(f"Der Beginn eines Abschnitts („{art}“) ist unbekannt; er beginnt auf einer neuen Seite.")
            art = "nextPage"
        p = PageSettings()
        mm = 25.4 / 1440
        sz, mar = sp.find(_W + "pgSz"), sp.find(_W + "pgMar")
        if sz is not None and _zahl(sz.get(_W + "w")) and _zahl(sz.get(_W + "h")):
            p.width_mm, p.height_mm = _zahl(sz.get(_W + "w")) * mm, _zahl(sz.get(_W + "h")) * mm
        if mar is not None:
            for quelle, name in (("top", "margin_top_mm"), ("bottom", "margin_bottom_mm"), ("left", "margin_left_mm"), ("right", "margin_right_mm"),
                                 ("header", "kopf_abstand_mm"), ("footer", "fuss_abstand_mm")):
                if _zahl(mar.get(_W + quelle)) is not None:
                    setattr(p, name, _zahl(mar.get(_W + quelle)) * mm)
        if cols is not None and int(_zahl(cols.get(_W + "num"), 1) or 1) > 1:
            p.spalten = int(_zahl(cols.get(_W + "num"), 1))
            p.spalten_abstand_mm = (_zahl(cols.get(_W + "space"), 720.0) or 0.0) * mm
            p.spalten_linie = cols.get(_W + "sep") in ("1", "true", "on")
            einzeln = cols.findall(_W + "col")
            if cols.get(_W + "equalWidth") in ("0", "false") and einzeln:
                p.spalten_raster_mm = [[(_zahl(c.get(_W + "w"), 0.0) or 0.0) * mm, (_zahl(c.get(_W + "space"), 0.0) or 0.0) * mm] for c in einzeln]
        self.wasserzeichen = None
        p.docx_roh = self._roh(sp, "sectPr", extra=("textDirection",))
        richtung = sp.find(_W + "textDirection")
        if richtung is not None:
            p.textrichtung = _TEXTRICHTUNG.get(richtung.get(_W + "val") or "", "waagerecht")
        p.genko = GK.lesen(d.settings.element, index)
        if p.genko:                                                   # das Dokumentraster entsteht beim Schreiben aus Genko neu
            p.docx_roh = GK.ohne_raster(p.docx_roh)
        hintergrund = d.element.find(_W + "background")
        farbe = hintergrund.get(_W + "color") if hintergrund is not None else None
        if farbe and farbe.lower() != "auto" and re.fullmatch(r"[0-9a-fA-F]{6}", farbe):
            p.color = "#" + farbe.lower()
        zeilen = sp.find(_W + "lnNumType")
        if zeilen is not None:
            p.zeilennummern = True
            p.zeilennummern_neu = {"newPage": "seite", "newSection": "abschnitt"}.get(zeilen.get(_W + "restart") or "", "")
            p.zeilennummern_start = int(_zahl(zeilen.get(_W + "start"), 0) or 0) + 1          # Word zählt den Startwert ab 0
            p.zeilennummern_intervall = max(1, int(_zahl(zeilen.get(_W + "countBy"), 1) or 1))
            p.zeilennummern_abstand_mm = max(0.0, float(_zahl(zeilen.get(_W + "distance"), 0) or 0) * 25.4 / 1440)   # Twips; fehlt: automatisch
        nummer = sp.find(_W + "pgNumType")
        if nummer is not None:
            p.seiten_format = _ZAHLENART.get(nummer.get(_W + "fmt") or "decimal", "dezimal")
            p.seiten_start = int(_zahl(nummer.get(_W + "start"), 0) or 0)
        trennung = d.settings.element.find(_W + "autoHyphenation")
        p.silbentrennung = trennung is not None and trennung.get(_W + "val") not in ("0", "false", "off")
        if index > 0:
            p.kopf_verknuepft, p.fuss_verknuepft = bool(s.header.is_linked_to_previous), bool(s.footer.is_linked_to_previous)
        if sp.find(_W + "pgBorders") is not None:
            try:
                p.border = seitenrahmen_aus_xml(sp.find(_W + "pgBorders"), self.d.settings.element)
            except E.Beziehung:
                self.report.warn("Ein Seitenrahmen mit Bildverweis wurde nicht übernommen.")
        self.hf_bilder = []
        p.header = self._text_hf(s.header, vorher.header if vorher else None, "kopf")
        p.footer = self._text_hf(s.footer, vorher.footer if vorher else None, "fuss")
        p.diff_first = bool(s.different_first_page_header_footer)
        if p.diff_first:
            p.first_header = self._text_hf(s.first_page_header, vorher.first_header if vorher and vorher.diff_first else None, "kopf1")
            p.first_footer = self._text_hf(s.first_page_footer, vorher.first_footer if vorher and vorher.diff_first else None, "fuss1")
        p.diff_even = gerade
        if gerade:
            p.even_header = self._text_hf(s.even_page_header, vorher.even_header if vorher and vorher.diff_even else None, "kopf2")
            p.even_footer = self._text_hf(s.even_page_footer, vorher.even_footer if vorher and vorher.diff_even else None, "fuss2")
        for a in self.hf_bilder:                                    # Bilder in der Zeile: unter dem Kopfabstand bzw. über dem Fußabstand
            if a.pop("zeile", False):
                a["yv"] = p.kopf_abstand_mm * 96 / 25.4 if a["ort"].startswith("kopf") else max(0.0, (p.height_mm - p.fuss_abstand_mm) * 96 / 25.4 - a["h"])
        geerbt = [dict(a) for a in (vorher.bilder if vorher is not None else []) if isinstance(a, dict)]
        p.bilder = self.hf_bilder + [a for a in geerbt if self._verknuepft(s, a.get("ort", "")) and not any(n.get("ort") == a.get("ort") for n in self.hf_bilder)]
        p.watermark = self.wasserzeichen or (dict(vorher.watermark) if vorher is not None and vorher.watermark and s.header.is_linked_to_previous else None)
        return p, _ABSCHNITT_ART[art]
