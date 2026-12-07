"""DOCX-Schreiber, Teil Tabellen und Blöcke: Tabellen mit Rahmen, Lage, Spaltenbreiten, Zeilenhöhen, verbundenen Zellen und die
Folge der Blöcke (Absätze, Tabellen) samt Inhaltssteuerelementen um Blöcke."""
from __future__ import annotations

from core.dokument import Absatz, Rahmen, Tabelle
import filter.docx.docx_erhalt as E
from filter.docx.docx_schreiber_hilfen import (EMU_JE_PX, PT_JE_PX, TWIP_FREIE_TABELLE, TWIP_JE_PX, _NACH_TBLBORDERS, _NACH_TCBORDERS, _Nicht, _einfuegen,
                                               _farbe)


class SchreiberTabelle:
    """Schreibt Tabellen in ein DOCX."""
    @staticmethod
    def _kante(angabe: str) -> tuple[str, str, str]:
        """Rahmenkante aus der Angabe: Farbe, Stärke, Art."""
        t = str(angabe).split("|")
        farbe = _farbe(t[0]) or "000000"
        try:
            breite = max(2, round(float(t[1]) * 8)) if len(t) > 1 else 6
        except ValueError:
            breite = 6
        art = {"gepunktet": "dotted", "gestrichelt": "dashed", "doppelt": "double"}.get(t[2] if len(t) > 2 else "einfach", "single")
        return art, str(breite), farbe

    def tabelle(self, container, t: Tabelle) -> None:
        """Tabelle mit Zeilen, Zellen und Rahmen schreiben."""
        from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        from docx.shared import Emu, Pt
        zeilen, spalten = len(t.zellen), (len(t.zellen[0]) if t.zellen else 0)
        if not zeilen or not spalten:
            return
        tab = container.add_table(rows=zeilen, cols=spalten)
        tab.autofit = False
        f = t.format
        for k in f:
            if k not in {"rahmen_breite", "rahmen_farbe", "rahmen_art", "kopfzeilen", "zeilenhoehe_exakt", "zellabstand", "zellpolster", "breite", "breite_art", "alt_text", "alt_titel", "vorlage",
                         "frei_x", "frei_y", "docx_roh", "docx_roh_zeilen"}:
                raise _Nicht(f"Tabellenformat {k}")
        tpr = tab._tbl.tblPr
        if f.get("vorlage") and self._tabellenstil(str(f["vorlage"])):
            tab.style = self.d.styles[str(f["vorlage"])]
        if f.get("rahmen_breite"):
            raender = OxmlElement("w:tblBorders")
            for kante in ("top", "left", "bottom", "right", "insideH", "insideV"):
                e = OxmlElement(f"w:{kante}")
                e.set(qn("w:val"), "single")
                e.set(qn("w:sz"), str(max(2, round(float(f["rahmen_breite"]) * PT_JE_PX * 8))))
                e.set(qn("w:space"), "0")
                e.set(qn("w:color"), _farbe(f.get("rahmen_farbe")) or "000000")
                raender.append(e)
            _einfuegen(tpr, raender, _NACH_TBLBORDERS)
        if f.get("alt_text"):
            beschr = OxmlElement("w:tblDescription")
            beschr.set(qn("w:val"), str(f["alt_text"]))
            _einfuegen(tpr, beschr, ("w:tblPrChange",))
        frei = "frei_x" in f or "frei_y" in f
        roh = [x for x in f.get(E.ROH) or () if not (frei and "tblpPr" in x)]             # die Lage aus dem Modell ersetzt eine erhaltene Lage der Datei
        if roh:
            E.einsetzen(tpr, roh, "tblPr")
        if frei:                                                                           # frei platzierte Tabelle: Lage ab dem Satzspiegel, der Text läuft darum herum
            lage = OxmlElement("w:tblpPr")
            for name, wert in (("leftFromText", TWIP_FREIE_TABELLE), ("rightFromText", TWIP_FREIE_TABELLE), ("vertAnchor", "margin"), ("horzAnchor", "margin"),
                               ("tblpX", round(float(f.get("frei_x") or 0.0) * TWIP_JE_PX)), ("tblpY", round(float(f.get("frei_y") or 0.0) * TWIP_JE_PX))):
                lage.set(qn(f"w:{name}"), str(wert))
            tpr.append(lage)
            E.ordnen(tpr, "tblPr")
        if t.spaltenbreiten and len(t.spaltenbreiten) == spalten and all(b > 0 for b in t.spaltenbreiten):
            breiten = [float(b) for b in t.spaltenbreiten]
        else:
            text_px = (self.page.width_mm - self.page.margin_left_mm - self.page.margin_right_mm) * 96 / 25.4
            breiten = [text_px / spalten] * spalten
        for c in range(spalten):
            tab.columns[c].width = Emu(int(breiten[c] * EMU_JE_PX))
        for r, zeile in enumerate(t.zellen):
            if r < len(t.zeilenhoehen) and t.zeilenhoehen[r]:
                tab.rows[r].height = Pt(float(t.zeilenhoehen[r]) * PT_JE_PX)
                tab.rows[r].height_rule = WD_ROW_HEIGHT_RULE.EXACTLY if r in (f.get("zeilenhoehe_exakt") or ()) else WD_ROW_HEIGHT_RULE.AT_LEAST
            if r < int(f.get("kopfzeilen") or 0):
                tab.rows[r]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            if (f.get("docx_roh_zeilen") or {}).get(str(r)):
                trpr = tab.rows[r]._tr.get_or_add_trPr()
                E.einsetzen(trpr, f["docx_roh_zeilen"][str(r)], "trPr")
            for c, z in enumerate(zeile):
                if z.verdeckt_von is not None:
                    continue
                zelle = tab.cell(r, c)
                tcpr = zelle._tc.get_or_add_tcPr()
                for k in z.format:
                    if k not in {"hintergrund", "vertikal", "rahmen_oben", "rahmen_unten", "rahmen_links", "rahmen_rechts", "docx_roh"}:
                        raise _Nicht(f"Zellformat {k}")
                zelle.width = Emu(int(sum(breiten[c:c + z.spaltenspanne]) * EMU_JE_PX))
                kanten = [(name, z.format.get(f"rahmen_{ort}")) for name, ort in (("top", "oben"), ("left", "links"), ("bottom", "unten"), ("right", "rechts"))]
                if any(k for _n, k in kanten):
                    raender = OxmlElement("w:tcBorders")
                    for name, angabe in kanten:
                        e = OxmlElement(f"w:{name}")
                        if angabe == "keine" or not angabe:
                            e.set(qn("w:val"), "nil")
                        else:
                            art, breite, farbe = self._kante(angabe)
                            e.set(qn("w:val"), art)
                            e.set(qn("w:sz"), breite)
                            e.set(qn("w:space"), "0")
                            e.set(qn("w:color"), farbe)
                        raender.append(e)
                    _einfuegen(tcpr, raender, _NACH_TCBORDERS)
                if _farbe(z.format.get("hintergrund")):
                    self._schattierung(tcpr, _farbe(z.format["hintergrund"]))
                if z.format.get("vertikal") in ("mitte", "unten"):
                    zelle.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER if z.format["vertikal"] == "mitte" else WD_CELL_VERTICAL_ALIGNMENT.BOTTOM
                if z.format.get(E.ROH):
                    E.einsetzen(tcpr, z.format[E.ROH], "tcPr")
                self.bloecke(zelle, z.bloecke, erste_leer=True)
        for r, zeile in enumerate(t.zellen):
            for c, z in enumerate(zeile):
                if z.verdeckt_von is None and (z.zeilenspanne > 1 or z.spaltenspanne > 1):
                    tab.cell(r, c).merge(tab.cell(r + z.zeilenspanne - 1, c + z.spaltenspanne - 1))

    @staticmethod
    def _block_sdt(b):
        """Gruppe des Inhaltssteuerelements des Blocks; ``None`` ohne."""
        sdt = b.format.get("docx_sdt") if isinstance(b, Absatz) else None
        return sdt.get("gruppe") if isinstance(sdt, dict) else None

    def _block(self, container, b) -> None:
        """Block (Absatz oder Tabelle) im Container schreiben."""
        if isinstance(b, Absatz):
            self.absatz(container, b)
        elif isinstance(b, Tabelle):
            self.tabelle(container, b)
        elif isinstance(b, Rahmen):
            raise _Nicht("Rahmen")

    # ---- Blöcke ----
    def bloecke(self, container, bloecke: list, erste_leer: bool = False) -> None:
        """Blöcke schreiben; in Zellen gehört der vorhandene leere Absatz dem ersten Block."""
        vorhanden = len(container.paragraphs) if erste_leer else 0
        i = 0
        while i < len(bloecke):
            gruppe = self._block_sdt(bloecke[i])
            if gruppe is None:
                self._block(container, bloecke[i])
                i += 1
                continue
            j = i
            while j < len(bloecke) and self._block_sdt(bloecke[j]) == gruppe:
                j += 1
            wurzel = container._tc if hasattr(container, "_tc") else container.element.body
            vorher = list(wurzel)
            for b in bloecke[i:j]:
                self._block(container, b)
            self._sdt_umhuellen(wurzel, vorher, bloecke[i].format["docx_sdt"])
            i = j
        if erste_leer and vorhanden:
            leer = container.paragraphs[0]
            if not leer.text and not leer._p.xpath(".//w:drawing") and len(container.paragraphs) > 1:
                leer._p.getparent().remove(leer._p)
        if erste_leer and not container.paragraphs:
            container.add_paragraph()
        if erste_leer and container._tc.xpath("./*[last()]")[0].tag.endswith("}tbl"):
            container.add_paragraph()                                  # eine Zelle endet immer mit einem Absatz
