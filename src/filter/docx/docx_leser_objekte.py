"""DOCX-Leser, Teil Objekte: Bilder, Diagramme, Formen, Textfelder (DrawingML und VML) und Gruppen, im Text oder frei verankert;
was das Modell nicht abbildet, bleibt als ``roh``-Objekt unverändert erhalten."""
from __future__ import annotations

from core.dokument import FreiesObjekt, InlineObjekt
from core.objekte.bilder.modell import format_erkennen
import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from filter.docx.docx_bildeffekte import effekte_aus_element
from filter.docx.docx_leser_hilfen import _BILDER, _NS, _R, _W, _Nicht, _val
import filter.docx.docx_diagramm as docx_diagramm
from filter.docx.docx_fuellung import thema_lesen
from filter.docx.docx_namensraeume import _A
from filter.docx.docx_gruppen import _WPG, gruppe_elemente, GRUPPE_URI


class LeserObjekte:
    """Liest Bilder, Diagramme und Formen aus einem DOCX."""
    def _bild(self, drawing, inline) -> InlineObjekt:
        """Bild, Diagramm oder Form der Zeichnung einlesen."""
        daten = drawing.find(f".//{{{_NS['a']}}}graphicData")
        if daten is not None and daten.get("uri", "").endswith("/chart"):
            return self._diagramm(daten, inline)
        if daten is not None and daten.get("uri", "") == GRUPPE_URI:
            return self._gruppe(drawing, inline)
        if daten is None or not daten.get("uri", "").endswith("/picture"):
            raise _Nicht("zusammengesetztes Objekt")
        blip = drawing.find(f".//{{{_NS['a']}}}blip")
        if blip is None or blip.find(f".//{{{_NS['a']}}}ext") is not None or blip.get(_R + "embed") is None:
            raise _Nicht("Bild ohne Datenteil oder mit Erweiterung")
        teil = self._bezugsteil.related_parts.get(blip.get(_R + "embed"))
        roh = teil.blob if teil is not None else None
        if not roh or format_erkennen(roh) not in _BILDER:
            raise _Nicht("Bildformat")
        ext = inline.find(f"{{{_NS['wp']}}}extent")
        breite, hoehe = float(ext.get("cx")) / 9525.0, float(ext.get("cy")) / 9525.0
        docpr = inline.find(f"{{{_NS['wp']}}}docPr")
        alt = (docpr.get("descr") or "") if docpr is not None else ""
        if docpr is not None and docpr.find(f".//{{http://schemas.microsoft.com/office/drawing/2017/decorative}}decorative") is not None:
            raise _Nicht("dekoratives Bild")
        self.bilder += 1
        schluessel = f"docx-bild-{self.bilder}"
        self.dok.ressourcen[schluessel] = roh
        liste = drawing.find(f".//{{{_NS['pic']}}}spPr/{{{_NS['a']}}}effectLst")
        fx = effekte_aus_element(liste) if liste is not None else {}
        return InlineObjekt(self.dok.neue_id(), "bild", breite, hoehe, schluessel, {"fx": fx} if fx else {}, alt)

    def _diagramm(self, daten, inline) -> InlineObjekt:
        """Natives Word-Diagramm als Objekt der Art „diagramm“: Rubriken, Reihen und Werte im Modell, gezeichnet vom Kern; der Diagrammteil bleibt zum Zurückschreiben erhalten."""
        chart = next((e for e in daten.iter() if isinstance(e.tag, str) and e.tag.endswith("}chart")), None)
        rid = chart.get(_R + "id") if chart is not None else None
        teil = self.d.part.related_parts.get(rid) if rid else None
        ext = inline.find(f"{{{_NS['wp']}}}extent")
        if teil is None or ext is None:
            raise _Nicht("Diagramm ohne Datenteil")
        d = docx_diagramm.diagramm_daten(teil.blob)
        if d is None:
            raise _Nicht("Diagrammart")
        breite, hoehe = float(ext.get("cx")) / 9525.0, float(ext.get("cy")) / 9525.0
        docpr = inline.find(f"{{{_NS['wp']}}}docPr")
        alt = ((docpr.get("descr") or docpr.get("name") or "") if docpr is not None else "") or d.get("titel") or "Diagramm"
        return InlineObjekt(self.dok.neue_id(), "diagramm", breite, hoehe, "", {"diagramm": d, "diagramm_xml": docx_diagramm.ohne_datenquelle(teil.blob)}, alt)

    def _vml_textfeld(self, pict) -> InlineObjekt:
        """Textfeld in VML, das in der Zeile steht, als Objekt der Art „textfeld“ (wie ein Textfeld in DrawingML); Schrift, Größe und Fettdruck aus der Absatzvorlage,
        wenn der Lauf sie nicht selbst angibt. Anderes VML bleibt beim bisherigen Weg."""
        d = F.textfeld_aus_vml(pict, self.stile)
        if d is None:
            raise _Nicht("VML-Objekt")
        innen = d["daten"]["daten"]
        absatz = d.pop("_vorlage_absatz", None)
        ppr = absatz.find(_W + "pPr") if absatz is not None else None
        stil_id = (_val(ppr.find(_W + "pStyle")) if ppr is not None else None) or self.standard_stil
        z = self._zeichenformat(stil_id, None, None)
        for ziel, quelle in (("schrift", "schrift"), ("pt", "groesse_pt")):
            if z.get(quelle) and (ziel == "schrift" and innen.get("schrift") == "Liberation Sans" or ziel == "pt" and innen.get("pt") == 11):
                innen[ziel] = z[quelle]
        if z.get("fett"):
            innen["fett"] = True
        return InlineObjekt(self.dok.neue_id(), d["art"], d["breite"], d["hoehe"], "", d["daten"], d["alt"])

    def _zeichnung(self, drawing, aus: list) -> None:
        """Eine Zeichnung im Lauf: im Text (``wp:inline``) oder frei verankert (``wp:anchor``)."""
        inline = drawing.find(f"{{{_NS['wp']}}}inline")
        if inline is not None:
            aus.append(self._objekt(drawing, inline))
            return
        anker = drawing.find(f"{{{_NS['wp']}}}anchor")
        if anker is None:
            raise _Nicht("Objekt ohne Verankerung")
        self._frei_objekt(drawing, anker)

    def _objekt(self, drawing, huelle) -> InlineObjekt:
        """Bild, Form oder Textfeld der Zeichnung als Objekt des Modells (``huelle``: ``wp:inline`` oder ``wp:anchor``)."""
        if not F.ist_form(drawing):
            return self._bild(drawing, huelle)
        try:
            d = F.form_aus_zeichnung(drawing, huelle, self._thema(), self._gruppenbild, self.stile)
        except (E.Beziehung, ValueError) as ex:
            raise _Nicht(f"Form oder Textfeld: {ex}") from ex
        return InlineObjekt(self.dok.neue_id(), d["art"], d["breite"], d["hoehe"], "", d["daten"], d["alt"])

    def _frei_objekt(self, drawing, anker) -> None:
        """Ein am Absatz oder an der Seite verankertes Bild als ``FreiesObjekt`` (Lage, Größe, Textumbruch)."""
        if self.in_tabelle:
            raise _Nicht("verankertes Objekt in einer Tabelle")
        wp = "{" + _NS["wp"] + "}"
        bild = self._objekt(drawing, anker)
        h, v = anker.find(wp + "positionH"), anker.find(wp + "positionV")
        if h is None or v is None:
            raise _Nicht("Lage des Objekts")
        bezug_h = {"page": "seite", "margin": "rand", "column": "spalte"}.get(h.get("relativeFrom"))
        bezug_v = {"page": "seite", "margin": "rand", "paragraph": "absatz", "line": "absatz"}.get(v.get("relativeFrom"))
        if bezug_h is None or bezug_v is None:
            raise _Nicht("Bezug des Objekts")
        werte = []
        for pos, erlaubt in ((h, ("left", "center", "right", "inside", "outside")), (v, ("top", "center", "bottom"))):
            ausr, versatz = "", 0.0
            al, off = pos.find(wp + "align"), pos.find(wp + "posOffset")
            if al is not None:
                if (al.text or "") not in erlaubt:
                    raise _Nicht("Ausrichtung des Objekts")
                ausr = al.text
            elif off is not None:
                versatz = float(off.text or 0) / 9525.0
            werte.append((ausr, versatz))
        if anker.find(wp + "wrapNone") is not None:
            umbruch = "hinter" if anker.get("behindDoc") in ("1", "true") else "vor"
        elif anker.find(wp + "wrapSquare") is not None:
            umbruch = "quadrat"
        elif anker.find(wp + "wrapTight") is not None or anker.find(wp + "wrapThrough") is not None:
            umbruch = "eng"
        elif anker.find(wp + "wrapTopAndBottom") is not None:
            umbruch = "oben_unten"
        else:
            raise _Nicht("Textumbruch des Objekts")
        docpr = anker.find(wp + "docPr")
        self.frei.append(FreiesObjekt(self.dok.neue_id(), 0, bild.art, bild.breite, bild.hoehe, bezug_h, werte[0][1], werte[0][0], bezug_v, werte[1][1], werte[1][0],
                                      umbruch, 0, bild.ressource, bild.daten, bild.alt_text,
                                      versteckt=docpr is not None and docpr.get("hidden") in ("1", "true")))

    def _alternativinhalt(self, kind, aus: list) -> None:
        """Alternativen Inhalt (Choice) einlesen."""
        wahl = kind.find("{http://schemas.openxmlformats.org/markup-compatibility/2006}Choice")
        zeichnung = wahl.find(_W + "drawing") if wahl is not None else None
        if zeichnung is None:
            raise _Nicht("Alternativinhalt")
        self._zeichnung(zeichnung, aus)                 # die Ausweichfassung (VML) bleibt unbeachtet

    def _oder_roh(self, element, aus: list, versuch) -> None:
        """Das Objekt abbilden; gelingt das nicht (Gruppen, SmartArt, VML außerhalb der Zeile, Formen mit besonderer Lage …), bleibt es als ``roh``-Objekt erhalten."""
        try:
            versuch()
        except _Nicht as ex:
            aus.append(self._roh_objekt(element, str(ex)))

    def _thema(self) -> dict:
        """Die Farben des Dokumentdesigns (für Farben aus dem Farbschema); ohne Designdatei die Standardwerte von Office."""
        if self._thema_cache is None:
            from lxml import etree
            from docx.opc.constants import RELATIONSHIP_TYPE as RT
            try:
                wurzel = etree.fromstring(self.d.part.part_related_by(RT.THEME).blob)
            except (KeyError, etree.XMLSyntaxError, ValueError):
                wurzel = None
            self._thema_cache = thema_lesen(wurzel)
        return self._thema_cache

    def _gruppenbild(self, rid: str):
        """Das Bild einer Gruppe als Ressource des Dokuments (Schlüssel), ``None`` wenn es fehlt oder kein bekanntes Rasterformat ist."""
        teil = self._bezugsteil.related_parts.get(rid)
        roh = teil.blob if teil is not None else None
        if not roh or format_erkennen(roh) not in _BILDER:
            return None
        self.bilder += 1
        schluessel = f"docx-bild-{self.bilder}"
        self.dok.ressourcen[schluessel] = roh
        return schluessel

    def _gruppe(self, drawing, huelle) -> InlineObjekt:
        """Eine Gruppe (``wpg:wgp``): ihre Teile (Formen, Textfelder, Bilder) zum Zeichnen; das Original bleibt für das Speichern erhalten."""
        elemente = gruppe_elemente(drawing, self._gruppenbild, self._thema(), self.stile)
        roh = self._roh_objekt(drawing, "Gruppe", melden=False)
        ext = huelle.find(f"{{{_NS['wp']}}}extent")
        breite, hoehe = float(ext.get("cx")) / 9525.0, float(ext.get("cy")) / 9525.0
        docpr = huelle.find(f"{{{_NS['wp']}}}docPr")
        alt = (docpr.get("descr") or "") if docpr is not None else ""
        daten = {"elemente": elemente, "xml": roh.daten["xml"], "teile": roh.daten["teile"], "grund": "Gruppe"}
        xf = drawing.find(f".//{_WPG}grpSpPr/{_A}xfrm")
        if xf is not None:                                                             # Drehung und Spiegelung der ganzen Gruppe
            if xf.get("rot"):
                grad = int(xf.get("rot")) / 60000.0
                daten["dreh"] = grad - 360 if grad > 180 else grad
            for k in ("flipH", "flipV"):
                if xf.get(k) in ("1", "true"):
                    daten[k] = True
        return InlineObjekt(self.dok.neue_id(), "gruppe", breite, hoehe, "", daten, alt)

    def _roh_objekt(self, element, grund: str, melden: bool = True) -> InlineObjekt:
        """Ein Objekt, das das Modell nicht abbildet, unverändert aufbewahren: der Quelltext (XML) und die Datenteile, auf die er verweist (Bilder, SmartArt-Daten …).
        Es steht als Platzhalter im Text und wird beim Speichern als DOCX wieder so geschrieben, wie es war. Verweise nach außen (verknüpfte Dateien) lassen sich nicht
        aufbewahren: dann bleibt es bei der Meldung, dass die Datei nicht geöffnet wird."""
        from lxml import etree
        r_ns = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
        teile: dict = {}
        for e in element.iter():
            for k, v in e.attrib.items():
                if not k.startswith(r_ns) or v in teile:
                    continue
                teil = self._bezugsteil.related_parts.get(v)
                if teil is None:
                    raise _Nicht(f"{grund} (Verweis {v} nicht aufbewahrbar)")
                schluessel = f"docx-roh-{self.dok.neue_id()}"
                self.dok.ressourcen[schluessel] = bytes(teil.blob)
                teile[v] = {"ressource": schluessel, "name": str(teil.partname), "typ": teil.content_type, "beziehung": self._bezugsteil.rels[v].reltype}
        ext = element.find(f".//{{{_NS['wp']}}}extent")
        docpr = element.find(f".//{{{_NS['wp']}}}docPr")
        try:
            breite, hoehe = float(ext.get("cx")) / 9525.0, float(ext.get("cy")) / 9525.0
        except (AttributeError, TypeError, ValueError):
            breite, hoehe = 96.0, 48.0
        if element.find(f".//{{{_NS['wp']}}}anchor") is not None:      # frei verankert (z. B. Kopfgrafik der Seite): nimmt im Text keinen Platz ein, bleibt aber erhalten
            breite, hoehe = 1.0, 1.0
        alt = (docpr.get("descr") or docpr.get("name") or "") if docpr is not None else ""
        if melden:
            self.report.warn(f"Ein Objekt ({grund}) wird nicht dargestellt, aber unverändert erhalten und beim Speichern als DOCX wieder geschrieben.")
        return InlineObjekt(self.dok.neue_id(), "roh", breite, hoehe, "", {"xml": etree.tostring(element, encoding="unicode"), "teile": teile, "grund": grund}, alt)
