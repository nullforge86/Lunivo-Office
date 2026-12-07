"""DOCX-Schreiber, Teil Zeichenformat: Schrift und Auszeichnungen eines Laufs, erweiterte Zeichenformate, Zeichen- und Tabellenvorlagen
als Stile der Datei, Schattierung (``w:shd``)."""
from __future__ import annotations

import filter.docx.docx_erhalt as E
from filter.docx.docx_schreiber_hilfen import _BETONUNG, _ERWEITERT, _NACH_SHD, _UNTER_ART, _ZEICHEN, _einfuegen, _farbe
import filter.docx.docx_effekte as docx_effekte


class SchreiberZeichen:
    """Schreibt Zeichenformate in ein DOCX."""
    def _zeichen(self, run, f: dict) -> None:
        """Zeichenformat auf den Lauf anwenden."""
        from docx.shared import Pt, RGBColor
        for k in f:
            if k not in _ZEICHEN and k not in _ERWEITERT and k not in self.nicht_gespeichert:
                self.nicht_gespeichert.add(k)                              # nicht still verwerfen: der Bericht nennt, was die DOCX-Datei nicht enthält
                self.report.warn(f"Die Zeichenformatierung „{k}“ wird in der DOCX-Datei nicht gespeichert.")
        name = f.get("schrift")
        if isinstance(name, (list, tuple)):
            name = name[0] if name else None
        if name:
            run.font.name = str(name)
            rpr = run._r.get_or_add_rPr()
            fonts = rpr.rFonts
            if fonts is not None:
                from docx.oxml.ns import qn
                for attr in ("w:eastAsia", "w:cs"):
                    fonts.set(qn(attr), str(name))
        if f.get("groesse_pt"):
            run.font.size = Pt(float(f["groesse_pt"]))
        if f.get("fett") or (f.get("gewicht") or 0) >= 600:
            run.font.bold = True
        if f.get("kursiv"):
            run.font.italic = True
        if f.get("unterstrichen"):
            run.font.underline = True
        if f.get("durchgestrichen"):
            run.font.strike = True
        if f.get("hoch_tief") == "hoch":
            run.font.superscript = True
        elif f.get("hoch_tief") == "tief":
            run.font.subscript = True
        if f.get("kapitaelchen"):
            run.font.small_caps = True
        if f.get("grossbuchstaben"):
            run.font.all_caps = True
        if _farbe(f.get("farbe")):
            run.font.color.rgb = RGBColor.from_string(_farbe(f["farbe"]))
        if _farbe(f.get("marker")):
            self._schattierung(run._r.get_or_add_rPr(), _farbe(f["marker"]))
        if f.get("sprache"):
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            lang = OxmlElement("w:lang")
            lang.set(qn("w:val"), str(f["sprache"]))
            run._r.get_or_add_rPr().append(lang)
        vorlage = self.dok.vorlagen.get(f.get("vorlage") or "")
        if vorlage is not None and vorlage.art == "zeichen":
            self._zeichenstil(vorlage.name)
            run.style = self.d.styles[vorlage.name]
        self._zeichen_erweitert(run, f)
        if f.get(E.ROH):
            E.einsetzen(run._r.get_or_add_rPr(), f[E.ROH], "rPr")

    def _zeichen_erweitert(self, run, f: dict) -> None:
        """Unterstreichungsart und -farbe, doppelt Durchgestrichen, Zeichenabstand, Skalierung, Position, Unterschneidung, Verstecktes, Raster, asiatische und komplexe
        Schrift, Betonungszeichen."""
        if not any(k in f for k in _ERWEITERT):
            return
        from docx.oxml.ns import qn
        W = E.W_NS
        rpr = run._r.get_or_add_rPr()
        if f.get("doppelt_durch"):
            run.font.double_strike = True
        if f.get("versteckt"):
            run.font.hidden = True
        if f.get("raster") is False:
            run.font.snap_to_grid = False
        u = rpr.find(qn("w:u"))
        if f.get("unterstrichen") and u is not None:
            if f.get("unter_art") in _UNTER_ART:
                u.set(qn("w:val"), _UNTER_ART[f["unter_art"]])
            if _farbe(f.get("unter_farbe")):
                u.set(qn("w:color"), _farbe(f["unter_farbe"]))
        neu: list[str] = []
        if f.get("zeichenabstand"):
            neu.append(f'<w:spacing xmlns:w="{W}" w:val="{round(float(f["zeichenabstand"]) * (15 if f.get("zeichenabstand_art") == 1 else 20))}"/>')
        if f.get("skalierung"):
            neu.append(f'<w:w xmlns:w="{W}" w:val="{round(float(f["skalierung"]))}"/>')
        if f.get("versatz_pt"):
            neu.append(f'<w:position xmlns:w="{W}" w:val="{round(float(f["versatz_pt"]) * 2)}"/>')
        if f.get("unterschneidung") is False:
            neu.append(f'<w:kern xmlns:w="{W}" w:val="0"/>')
        if f.get("betonung") in _BETONUNG:
            neu.append(f'<w:em xmlns:w="{W}" w:val="{_BETONUNG[f["betonung"]]}"/>')
        for schluessel, attr in (("font_asien", "w:eastAsia"), ("font_komplex", "w:cs")):
            familie = str(f.get(schluessel) or "").split("|")[0]
            if familie:
                if rpr.rFonts is None:
                    run.font.name = str(f.get("schrift") if isinstance(f.get("schrift"), str) and f.get("schrift") else "Liberation Sans")
                rpr.rFonts.set(qn(attr), familie)
        E.einsetzen(rpr, neu, "rPr")
        effekt = f.get("effekt")
        if effekt:
            if isinstance(effekt, str):
                effekt = {}
            docx_effekte.in_rpr(rpr, {**docx_effekte.EFFEKT, **effekt})

    def _stil_xml_einsetzen(self, v) -> bool:
        """Die Stile (Basisstile zuerst), die der Leser als XML erhalten hat, in ``styles.xml`` setzen, soweit es ihre Kennung dort noch nicht gibt."""
        from docx.oxml import parse_xml
        from docx.oxml.ns import qn
        liste = v.zusatz.get("docx_stil_xml") or []
        if not liste:
            return False
        wurzel = self.d.styles.element
        vorhanden = {e.get(qn("w:styleId")) for e in wurzel.findall(qn("w:style"))}
        for xml in liste:
            e = parse_xml(xml)
            if e.get(qn("w:styleId")) not in vorhanden:
                wurzel.append(e)
                vorhanden.add(e.get(qn("w:styleId")))
        return True

    def _zeichenstil(self, name: str) -> None:
        """Eine Zeichenvorlage des Modells als Zeichenstil der Datei anlegen (einmal)."""
        if name in self._eigene_stile:
            return
        self._eigene_stile.add(name)
        v = self.dok.vorlagen[name]
        if self._stil_xml_einsetzen(v):
            return
        from docx.enum.style import WD_STYLE_TYPE
        from docx.shared import Pt, RGBColor
        try:
            stil = self.d.styles.add_style(name, WD_STYLE_TYPE.CHARACTER)
        except ValueError:
            return
        z = v.zeichen
        if z.get("schrift"):
            stil.font.name = str(z["schrift"] if isinstance(z["schrift"], str) else z["schrift"][0])
        if z.get("groesse_pt"):
            stil.font.size = Pt(float(z["groesse_pt"]))
        for name_z, ziel in (("fett", "bold"), ("kursiv", "italic"), ("unterstrichen", "underline"), ("durchgestrichen", "strike")):
            if z.get(name_z):
                setattr(stil.font, ziel, True)
        if _farbe(z.get("farbe")):
            stil.font.color.rgb = RGBColor.from_string(_farbe(z["farbe"]))

    def _tabellenstil(self, name: str) -> bool:
        """Eine Tabellenvorlage des Modells als Tabellenstil der Datei anlegen (einmal); ``True``, wenn es sie jetzt gibt."""
        if name in self._eigene_stile:
            return True
        v = self.dok.vorlagen.get(name)
        if v is None or v.art != "tabelle" or not self._stil_xml_einsetzen(v):
            return False
        self._eigene_stile.add(name)
        return True

    @staticmethod
    def _schattierung(eltern, fuell: str) -> None:
        """``w:shd`` an die schemagerechte Stelle von ``w:rPr``, ``w:pPr`` oder ``w:tcPr`` setzen."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        for alt in eltern.findall(qn("w:shd")):
            eltern.remove(alt)
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), fuell)
        art = eltern.tag.rsplit("}", 1)[-1]
        _einfuegen(eltern, shd, _NACH_SHD[art])
