"""DOCX-Schreiber, Teil Objekte: Bilder im Text und frei verankert, Formen und Textfelder, Diagramme, erhaltene Objekte, Verankerung
(``wp:anchor``) und Bildeffekte."""
from __future__ import annotations

import io

from core.dokument import InlineObjekt
from core.objekte.bilder.modell import format_erkennen, FORMATE
import filter.docx.docx_formen as F
from filter.docx.docx_schreiber_hilfen import EMU_JE_PX, _FORMEN, _OBJEKT_DATEN, _RASTER, _Nicht
from filter.docx.docx_bildeffekte import effekte_zu_xml
from filter.docx.docx_formen_schreiben import zeichnung_neu, groesse_setzen


class SchreiberObjekte:
    """Schreibt Bilder und Formen in ein DOCX."""
    def _frei(self, para, o) -> None:
        """Ein frei verankertes Bild als ``wp:anchor`` (Lage, Größe, Textumbruch) im Absatz."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        from docx.shared import Emu
        if o.art in _FORMEN or (o.art == "wordart" and o.daten.get("docx_roh")):
            self._form_frei(para, o)
            return
        if o.art == "gruppe" and o.daten.get("xml"):
            self._roh_lauf(para, o, o)
            return
        if o.art != "bild" or o.daten.get("dekorativ"):
            raise _Nicht("freies Objekt")
        self._ohne_effekte(o.daten)
        original = self.dok.ressourcen.get(o.ressource)
        roh = self._bildbytes(original, o.breite) if original else None
        if not roh:
            fmt = format_erkennen(original) if original else None
            self.report.warn(f"Ein frei positioniertes Bild im Format {fmt.upper()} wird in der DOCX-Datei nicht gespeichert (nur als Bild im Text möglich)."
                             if fmt else "Ein Bild war nicht lesbar und fehlt in der DOCX-Datei.")
            return
        form = para.add_run().add_picture(io.BytesIO(roh), width=Emu(int(o.breite * EMU_JE_PX)), height=Emu(int(o.hoehe * EMU_JE_PX)))
        inline = form._inline
        self._bildeffekte(inline, o.daten)
        self.bilder += 1
        docpr = inline.docPr
        docpr.set("id", str(self.bilder))
        docpr.set("name", f"Bild {self.bilder}")
        if o.alt_text:
            docpr.set("descr", o.alt_text)
        if o.versteckt:
            docpr.set("hidden", "1")
        anker = OxmlElement("wp:anchor")
        for name, wert in (("distT", "0"), ("distB", "0"), ("distL", "114300"), ("distR", "114300"), ("simplePos", "0"), ("relativeHeight", str(251658240 + self.bilder)),
                           ("behindDoc", "1" if o.umbruch == "hinter" else "0"), ("locked", "0"), ("layoutInCell", "1"), ("allowOverlap", "1")):
            anker.set(name, wert)
        einfach = OxmlElement("wp:simplePos")
        einfach.set("x", "0")
        einfach.set("y", "0")
        anker.append(einfach)
        for tag, bezug, bezuege, ausr, versatz in (("wp:positionH", o.bezug_h, {"seite": "page", "rand": "margin", "spalte": "column"}, o.ausr_h, o.x),
                                                   ("wp:positionV", o.bezug_v, {"seite": "page", "rand": "margin", "absatz": "paragraph"}, o.ausr_v, o.y)):
            pos = OxmlElement(tag)
            pos.set("relativeFrom", bezuege.get(bezug, "column" if tag.endswith("H") else "paragraph"))
            if ausr:
                kind = OxmlElement("wp:align")
                kind.text = ausr
            else:
                kind = OxmlElement("wp:posOffset")
                kind.text = str(int(float(versatz) * EMU_JE_PX))
            pos.append(kind)
            anker.append(pos)
        anker.append(inline.extent)
        rand = OxmlElement("wp:effectExtent")
        for name in ("l", "t", "r", "b"):
            rand.set(name, "0")
        anker.append(rand)
        polygon = ('<wp:wrapPolygon xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" edited="0"><wp:start x="0" y="0"/>'
                   '<wp:lineTo x="0" y="21600"/><wp:lineTo x="21600" y="21600"/><wp:lineTo x="21600" y="0"/><wp:lineTo x="0" y="0"/></wp:wrapPolygon>')
        from docx.oxml import parse_xml
        if o.umbruch == "quadrat":
            umbruch = OxmlElement("wp:wrapSquare")
            umbruch.set("wrapText", "bothSides")
        elif o.umbruch in ("eng", "durch"):
            umbruch = OxmlElement("wp:wrapTight" if o.umbruch == "eng" else "wp:wrapThrough")
            umbruch.set("wrapText", "bothSides")
            umbruch.append(parse_xml(polygon))
        elif o.umbruch == "oben_unten":
            umbruch = OxmlElement("wp:wrapTopAndBottom")
        else:
            umbruch = OxmlElement("wp:wrapNone")
        anker.append(umbruch)
        anker.append(docpr)
        rahmen = inline.find("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}cNvGraphicFramePr")
        if rahmen is not None:                                                        # in der Datei optional; python-docx bietet es nicht als Eigenschaft an
            anker.append(rahmen)
        anker.append(inline.graphic)
        inline.getparent().replace(inline, anker)

    def _form_lauf(self, para, art: str, breite: float, hoehe: float, daten: dict, lage) -> None:
        """Form oder Textfeld als Lauf mit ``w:drawing``: das erhaltene Original (mit Größe aus dem Modell) oder, ohne Original, eine neu erzeugte Zeichnung."""
        from docx.oxml import parse_xml
        self.bilder += 1
        roh = daten.get("docx_roh")
        if roh:
            zeichnung = parse_xml(roh)
            if zeichnung.tag.endswith("}pict"):                                  # Textfeld in VML: das erhaltene Original unverändert zurückschreiben
                para.add_run()._r.append(zeichnung)
                return
            groesse_setzen(zeichnung, breite, hoehe, self.bilder)
        else:
            zeichnung = parse_xml(zeichnung_neu(art, breite, hoehe, daten, self.bilder, bild_rid=self._fuellbild_rid))
        if lage is not None:
            self._verankern(zeichnung, lage)
        para.add_run()._r.append(zeichnung)

    def _fuellbild_rid(self, name):
        """Die Beziehung (``rId``) zu einem Füllbild der Form; das Bild kommt aus den Ressourcen des Dokuments. ``None``, wenn es fehlt oder kein Rasterbild ist."""
        import io
        roh = self.dok.ressourcen.get(str(name or ""))
        if not roh or format_erkennen(roh) not in _RASTER:
            self.report.warn("Eine Bildfüllung konnte nicht in die DOCX-Datei geschrieben werden (Format oder Daten fehlen); die Form bleibt ohne Füllung.")
            return None
        rid, _bild = self.d.part.get_or_add_image(io.BytesIO(roh))
        return rid

    def _form_frei(self, para, o) -> None:
        """Frei verankerte Form schreiben."""
        self._form_lauf(para, o.art, o.breite, o.hoehe, {**o.daten, "alt": o.alt_text or o.daten.get("alt", "")}, o)

    def _verankern(self, zeichnung, o) -> None:
        """Die Verankerung der Zeichnung (``wp:anchor``) mit Lage und Umbruch des Modells: Ein erhaltenes ``wp:anchor`` bekommt nur die Lage, ein ``wp:inline`` wird zum Anker."""
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        wp = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
        huelle = zeichnung[0]
        docpr = huelle.find(wp + "docPr")
        if docpr is not None:                       # ausgeblendet (Auswahlbereich); eingeblendet verschwindet auch die Angabe des Originals
            if o.versteckt:
                docpr.set("hidden", "1")
            else:
                docpr.attrib.pop("hidden", None)

        def lage(tag, bezug, bezuege, ausr, versatz):
            """Lage-Element für die Verankerung."""
            pos = OxmlElement(tag)
            pos.set("relativeFrom", bezuege.get(bezug, "column" if tag.endswith("H") else "paragraph"))
            if ausr:
                kind = OxmlElement("wp:align")
                kind.text = ausr
            else:
                kind = OxmlElement("wp:posOffset")
                kind.text = str(int(float(versatz) * EMU_JE_PX))
            pos.append(kind)
            return pos

        h = lage("wp:positionH", o.bezug_h, {"seite": "page", "rand": "margin", "spalte": "column"}, o.ausr_h, o.x)
        v = lage("wp:positionV", o.bezug_v, {"seite": "page", "rand": "margin", "absatz": "paragraph"}, o.ausr_v, o.y)
        if huelle.tag == wp + "anchor":
            for tag, neu in (("positionH", h), ("positionV", v)):
                alt = huelle.find(wp + tag)
                if alt is not None:
                    huelle.replace(alt, neu)
                else:
                    huelle.find(wp + "extent").addprevious(neu)
            return
        anker = OxmlElement("wp:anchor")
        for name, wert in (("distT", "0"), ("distB", "0"), ("distL", "114300"), ("distR", "114300"), ("simplePos", "0"), ("relativeHeight", str(251658240 + self.bilder)),
                           ("behindDoc", "1" if o.umbruch == "hinter" else "0"), ("locked", "0"), ("layoutInCell", "1"), ("allowOverlap", "1")):
            anker.set(name, wert)
        einfach = OxmlElement("wp:simplePos")
        einfach.set("x", "0")
        einfach.set("y", "0")
        anker.append(einfach)
        anker.append(h)
        anker.append(v)
        anker.append(huelle.find(wp + "extent"))
        rand = OxmlElement("wp:effectExtent")
        for name in ("l", "t", "r", "b"):
            rand.set(name, "0")
        anker.append(rand)
        if o.umbruch in ("quadrat", "eng", "durch"):
            umbruch = OxmlElement("wp:wrapSquare")
            umbruch.set("wrapText", "bothSides")
        elif o.umbruch == "oben_unten":
            umbruch = OxmlElement("wp:wrapTopAndBottom")
        else:
            umbruch = OxmlElement("wp:wrapNone")
        anker.append(umbruch)
        anker.append(huelle.find(wp + "docPr"))
        anker.append(huelle.find(wp + "cNvGraphicFramePr") if huelle.find(wp + "cNvGraphicFramePr") is not None else OxmlElement("wp:cNvGraphicFramePr"))
        anker.append(huelle.find("{http://schemas.openxmlformats.org/drawingml/2006/main}graphic"))
        zeichnung.replace(huelle, anker)

    def _bildbytes(self, roh: bytes, breite: float) -> bytes | None:
        """Die Bytes eines Rasterbildes für python-docx (JPEG, PNG, GIF, BMP, TIFF im Original). Andere Formate (SVG, WebP, Metafile) schreibt ``_bild_roh`` im
        Originalformat: ``None``."""
        return roh if format_erkennen(roh) in _RASTER else None

    def _bild_roh(self, para, roh: bytes, x: InlineObjekt) -> bool:
        """Ein Bild, das python-docx nicht kennt (EMF, WMF, SVG, WebP), unverändert als Bildteil schreiben — nichts geht verloren, nichts wird umgerechnet.
        Word zeigt EMF und WMF immer; SVG und WebP je nach Version (ältere Fassungen zeigen einen Platzhalter): darauf weist der Bericht hin."""
        fmt = format_erkennen(roh)
        if fmt not in FORMATE:
            return False
        try:
            from docx.opc.packuri import PackURI
            from docx.opc.part import Part
            from docx.oxml import parse_xml
            endung, medientyp = FORMATE[fmt]
            self.bilder += 1
            teil = Part(PackURI(f"/word/media/lunivo{self.bilder}.{endung}"), medientyp, roh, self.d.part.package)
            rid = self.d.part.relate_to(teil, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
            alt = (x.alt_text or "").replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
            lauf = parse_xml(
                '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
                'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing>'
                f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{int(x.breite * EMU_JE_PX)}" cy="{int(x.hoehe * EMU_JE_PX)}"/>'
                f'<wp:docPr id="{self.bilder}" name="Bild {self.bilder}" descr="{alt}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{self.bilder}" name="Bild {self.bilder}"/><pic:cNvPicPr/></pic:nvPicPr>'
                f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{int(x.breite * EMU_JE_PX)}" cy="{int(x.hoehe * EMU_JE_PX)}"/></a:xfrm>'
                '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
            para._p.append(lauf)
            if fmt in ("svg", "webp"):
                self.report.warn(f"Ein Bild im Format {fmt.upper()} wurde unverändert in die DOCX-Datei geschrieben; ältere Word-Versionen zeigen es eventuell nicht an.")
            return True
        except Exception:                                                        # noqa: BLE001 — dann bleibt der Hinweis „nicht lesbar“
            return False

    def _diagramm_lauf(self, para, x: InlineObjekt) -> bool:
        """Ein beim Lesen erkanntes Word-Diagramm wieder als echtes Diagramm schreiben (Diagrammteil in ``word/charts``); ohne Erfolg bleibt es ein Bild."""
        try:
            from docx.opc.packuri import PackURI
            from docx.opc.part import Part
            from docx.oxml import parse_xml
            self.diagramme = getattr(self, "diagramme", 0) + 1
            teil = Part(PackURI(f"/word/charts/chart{self.diagramme}.xml"), "application/vnd.openxmlformats-officedocument.drawingml.chart+xml",
                        x.daten["diagramm_xml"].encode("utf-8"), self.d.part.package)
            rid = self.d.part.relate_to(teil, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart")
            self.bilder += 1
            alt = (x.alt_text or "").replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
            lauf = parse_xml(
                '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
                'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing>'
                f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{int(x.breite * EMU_JE_PX)}" cy="{int(x.hoehe * EMU_JE_PX)}"/>'
                f'<wp:docPr id="{self.bilder}" name="Diagramm {self.bilder}" descr="{alt}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart">'
                f'<c:chart r:id="{rid}"/></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
            para._p.append(lauf)
            return True
        except Exception:                                                        # noqa: BLE001 — dann bleibt das Bild
            return False

    @staticmethod
    def _bildeffekte(huelle, daten: dict) -> None:
        """Schatten, Leuchten, Spiegelung und weiche Kanten des Bildes als ``a:effectLst`` in ``pic:spPr``."""
        from docx.oxml import parse_xml
        xml = effekte_zu_xml(daten.get("fx"))
        sp = huelle.find(".//{http://schemas.openxmlformats.org/drawingml/2006/picture}spPr") if xml else None
        if sp is not None:
            sp.append(parse_xml(xml))

    def _ohne_effekte(self, daten: dict) -> None:
        """Angaben eines Bildes, die DOCX hier nicht trägt (Effekte wie Schatten, Leuchten, Spiegelung, Zuschnitt), nicht still verwerfen: Der Bericht nennt sie."""
        for k in daten:
            if k not in _OBJEKT_DATEN and k not in self.nicht_gespeichert:
                self.nicht_gespeichert.add(k)
                self.report.warn(f"Die Bildangabe „{k}“ (zum Beispiel Effekte) wird in der DOCX-Datei nicht gespeichert; das Bild selbst ist enthalten.")

    def _roh_lauf(self, para, x: InlineObjekt, lage=None) -> None:
        """Ein beim Lesen aufbewahrtes Objekt (``roh``: Gruppe, SmartArt, VML …) mit seinen Datenteilen unverändert zurückschreiben."""
        from docx.opc.packuri import PackURI
        from docx.opc.part import Part
        from docx.oxml import parse_xml
        r_ns = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
        try:
            element = parse_xml(x.daten["xml"])
            neu: dict = {}
            for rid, t in (x.daten.get("teile") or {}).items():
                blob = self.dok.ressourcen.get(t.get("ressource", ""))
                if blob is None:
                    raise ValueError("Datenteil fehlt")
                self.roh_teile = getattr(self, "roh_teile", 0) + 1
                name = str(t["name"])
                stamm, punkt, endung = name.rpartition(".")
                teil = Part(PackURI(f"{stamm}-lunivo{self.roh_teile}{punkt}{endung}" if punkt else f"{name}-lunivo{self.roh_teile}"), t["typ"], bytes(blob), self.d.part.package)
                neu[rid] = self.d.part.relate_to(teil, t["beziehung"])
            for e in element.iter():
                for k, v in list(e.attrib.items()):
                    if k.startswith(r_ns) and v in neu:
                        e.set(k, neu[v])
            if lage is not None:                                                     # frei verankert: Lage und Umbruch des Modells
                self._verankern(element, lage)
            lauf = parse_xml('<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>')
            lauf.append(element)
            para._p.append(lauf)
        except Exception:                                                        # noqa: BLE001
            self.report.warn("Ein aufbewahrtes Objekt (" + str(x.daten.get("grund", "")) + ") konnte nicht in die DOCX-Datei geschrieben werden.")

    def _bild(self, para, x: InlineObjekt) -> None:
        """Bild im Text schreiben."""
        from docx.shared import Emu
        if x.art == "roh" or (x.art == "gruppe" and x.daten.get("xml")):
            self._roh_lauf(para, x)
            return
        if x.art in _FORMEN or (x.art == "wordart" and x.daten.get("docx_roh")):
            self._form_lauf(para, x.art, x.breite, x.hoehe, x.daten, None)
            return
        if x.art == "diagramm" and x.daten.get("diagramm_xml"):
            if not self._diagramm_lauf(para, x):
                self.report.warn("Ein Diagramm konnte nicht in die DOCX-Datei geschrieben werden.")
            return
        if x.art != "bild" or x.daten.get("dekorativ") or x.format:
            raise _Nicht("Objekt im Text")
        self._ohne_effekte(x.daten)
        original = self.dok.ressourcen.get(x.ressource)
        roh = self._bildbytes(original, x.breite) if original else None
        if not roh:
            if original and self._bild_roh(para, original, x):
                return
            self.report.warn("Ein Bild war nicht lesbar und fehlt in der DOCX-Datei.")
            return
        form = para.add_run().add_picture(io.BytesIO(roh), width=Emu(int(x.breite * EMU_JE_PX)), height=Emu(int(x.hoehe * EMU_JE_PX)))
        self._bildeffekte(form._inline, x.daten)
        if x.alt_text:
            form._inline.docPr.set("descr", x.alt_text)
        self.bilder += 1
        form._inline.docPr.set("id", str(self.bilder))
        form._inline.docPr.set("name", f"Bild {self.bilder}")
