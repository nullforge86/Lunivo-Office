"""DOCX-Leser, Teil Tabellen und Blöcke: Tabellen mit Rahmen, Lage, Gitter, verbundenen Zellen und Zeilenhöhen, die Folge der
Blöcke (Absätze, Tabellen), Inhaltssteuerelemente um Blöcke, Textmarken zwischen Absätzen und fremde Blockelemente."""
from __future__ import annotations

from core.dokument import Absatz, Lauf, Tabelle, Zelle
import filter.docx.docx_erhalt as E
from filter.docx.docx_leser_hilfen import PX_JE_TWIP, _W, _Nicht, _farbe, _name, _val, _zahl


class LeserTabelle:
    """Liest Tabellen mit Rahmen und Zellen aus einem DOCX."""
    def _rahmen(self, tblpr, stil_id: str | None) -> dict:
        """Rahmen der Tabelle aus Stil und Eigenschaften."""
        quellen = [s.find(f"{_W}tblPr/{_W}tblBorders") for s in self.stile.kette(stil_id)] + [tblpr.find(_W + "tblBorders") if tblpr is not None else None]
        raender = None
        for q in quellen:
            if q is not None:
                raender = q
        if raender is None:
            return {}
        sichtbar = [k for k in raender if _val(k) not in (None, "nil", "none")]
        if not sichtbar:
            return {}
        k = sichtbar[0]
        pt = (_zahl(k.get(_W + "sz"), 4) or 4) / 8.0
        return {"rahmen_breite": pt / 0.75, "rahmen_farbe": _farbe(k.get(_W + "color")) or "#000000"}

    @staticmethod
    def _sechs_gleich(bd) -> bool:
        """Ob ``w:tblBorders`` alle sechs Kanten mit derselben Linie nennt (nur dann fasst das Modell sie vollständig)."""
        werte = set()
        for n in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = bd.find(_W + n)
            if e is None:
                return False
            werte.add((e.get(_W + "val"), e.get(_W + "sz"), e.get(_W + "color")))
        return len(werte) == 1

    def tabelle(self, tbl) -> Tabelle:
        """Tabelle einlesen."""
        tblpr = tbl.find(_W + "tblPr")
        stil_id = _val(tblpr.find(_W + "tblStyle")) if tblpr is not None else None
        bd = tblpr.find(_W + "tblBorders") if tblpr is not None else None
        format = self._rahmen(tblpr, stil_id)
        abst = tblpr.find(_W + "tblCellSpacing") if tblpr is not None else None            # Word setzt Zellen ohne Zwischenraum, sofern die Tabelle keinen verlangt
        format["zellabstand"] = (_zahl(abst.get(_W + "w"), 0.0) or 0.0) * PX_JE_TWIP if abst is not None else 0.0
        mar = tblpr.find(_W + "tblCellMar") if tblpr is not None else None
        if mar is not None:                                          # Zellrand oben/unten bestimmt die Zeilenhöhe; die Datei behält ihre Angabe in ``docx_roh``
            oben = mar.find(_W + "top")
            if oben is not None and _zahl(oben.get(_W + "w")) is not None:
                format["zellpolster"] = _zahl(oben.get(_W + "w")) * PX_JE_TWIP
        lage = tblpr.find(_W + "tblpPr") if tblpr is not None else None                     # frei platzierte Tabelle: das Modell fasst die Lage ab dem Satzspiegel
        lage_gelesen = (lage is not None and lage.get(_W + "horzAnchor") == "margin" and lage.get(_W + "vertAnchor") == "margin"
                        and lage.get(_W + "tblpXSpec") is None and lage.get(_W + "tblpYSpec") is None)
        if lage_gelesen:
            format["frei_x"] = (_zahl(lage.get(_W + "tblpX"), 0.0) or 0.0) * PX_JE_TWIP
            format["frei_y"] = (_zahl(lage.get(_W + "tblpY"), 0.0) or 0.0) * PX_JE_TWIP
        roh = self._roh(tblpr, "tblPr", {"tblW", "tblLayout"} | ({"tblpPr"} if lage_gelesen else set()), set() if bd is None or self._sechs_gleich(bd) else {"tblBorders"})
        if roh:
            format[E.ROH] = roh
        vorlage = self._tabellenvorlage(stil_id)
        if vorlage:
            format["vorlage"] = vorlage
        zeilen_roh: dict = {}
        if tblpr is not None and tblpr.find(_W + "tblDescription") is not None:
            format["alt_text"] = _val(tblpr.find(_W + "tblDescription")) or ""
        gitter = tbl.find(_W + "tblGrid")
        spalten_breiten = [(_zahl(g.get(_W + "w"), 0.0) or 0.0) * PX_JE_TWIP for g in gitter.findall(_W + "gridCol")] if gitter is not None else []
        zeilen_el = tbl.findall(_W + "tr")
        reihen: list[list] = []
        hoehen: list[float] = []
        exakt: list[int] = []
        kopf = 0
        for r, tr in enumerate(zeilen_el):
            trpr = tr.find(_W + "trPr")
            hoehe = 0.0
            if trpr is not None:
                for k in trpr:
                    if _name(k) == "trHeight":
                        hoehe = (_zahl(_val(k), 0.0) or 0.0) * PX_JE_TWIP
                        if k.get(_W + "hRule") == "exact":
                            exakt.append(r)
                    elif _name(k) == "tblHeader":
                        kopf = max(kopf, r + 1)
                roh_zeile = self._roh(trpr, "trPr")
                if roh_zeile:
                    zeilen_roh[str(r)] = roh_zeile
            hoehen.append(hoehe)
            zeile = []
            for tc in tr.findall(_W + "tc"):
                zeile.append(tc)
            reihen.append(zeile)
        if not reihen:                                                # Tabelle ohne Zeilen: Word schreibt das nicht, andere Programme manchmal
            self.report.warn("Eine leere Tabelle wurde nicht übernommen.")
            return Absatz(self.dok.neue_id())
        # Gitter aufbauen: je Zelle (Zeile, Spalte, Spaltenspanne, vMerge)
        belegt: list[list] = []
        for r, zeile in enumerate(reihen):
            c = 0
            ausgabe: list = []
            for tc in zeile:
                tcpr = tc.find(_W + "tcPr")
                spanne = int(_zahl(_val(tcpr.find(_W + "gridSpan")) if tcpr is not None else None, 1) or 1)
                vm = tcpr.find(_W + "vMerge") if tcpr is not None else None
                ausgabe.append((c, spanne, tc, None if vm is None else (_val(vm) or "continue")))
                c += spanne
            belegt.append(ausgabe)
        spalten = max(max((c + s for c, s, _t, _v in zeile), default=0) for zeile in belegt) or 1
        gitter_zellen: list[list] = [[None] * spalten for _ in belegt]
        ursprung: dict = {}
        for r, zeile in enumerate(belegt):
            for c, spanne, tc, vm in zeile:
                if vm == "continue" and (r - 1, c) in ursprung:
                    o = ursprung[(r - 1, c)]
                    ursprung[(r, c)] = o
                    z0 = gitter_zellen[o[0]][o[1]]
                    z0.zeilenspanne = r - o[0] + 1
                    for dc in range(spanne):
                        gitter_zellen[r][c + dc] = Zelle([Absatz(self.dok.neue_id())], {}, 1, 1, o)
                    continue
                z = self._zelle(tc)
                z.spaltenspanne = spanne
                gitter_zellen[r][c] = z
                ursprung[(r, c)] = (r, c)
                for dc in range(1, spanne):
                    gitter_zellen[r][c + dc] = Zelle([Absatz(self.dok.neue_id())], {}, 1, 1, (r, c))
        for zeile in gitter_zellen:
            for c in range(spalten):
                if zeile[c] is None:
                    zeile[c] = Zelle([Absatz(self.dok.neue_id())])
        breiten = spalten_breiten if len(spalten_breiten) == spalten and all(b > 0 for b in spalten_breiten) else [0.0] * spalten
        if kopf:
            format["kopfzeilen"] = kopf
        if zeilen_roh:
            format["docx_roh_zeilen"] = zeilen_roh
        if exakt:
            format["zeilenhoehe_exakt"] = exakt
        return Tabelle(self.dok.neue_id(), gitter_zellen, breiten, hoehen, format)

    def _zelle(self, tc) -> Zelle:
        """Zelle mit Format und Inhalt einlesen."""
        tcpr = tc.find(_W + "tcPr")
        format: dict = {}
        original: set = set()                                        # Eigenschaften, die das Modell nicht ganz fasst und die deshalb im Original bleiben
        for k in (tcpr if tcpr is not None else ()):
            n = _name(k)
            if n in ("tcW", "gridSpan", "vMerge"):
                continue
            if n == "shd":
                if _farbe(k.get(_W + "fill")):
                    format["hintergrund"] = _farbe(k.get(_W + "fill"))
            elif n == "vAlign":
                if _val(k) in ("center", "bottom"):
                    format["vertikal"] = "mitte" if _val(k) == "center" else "unten"
            elif n == "tcBorders":
                if any(_name(kante) not in ("top", "bottom", "left", "start", "right", "end") for kante in k):
                    original.add("tcBorders")                                     # Diagonalen und innere Linien: das Original bleibt erhalten
                    continue
                for kante in k:
                    ort = {"top": "oben", "bottom": "unten", "left": "links", "start": "links", "right": "rechts", "end": "rechts"}.get(_name(kante))
                    if _val(kante) in (None, "nil", "none"):
                        format[f"rahmen_{ort}"] = "keine"
                    else:
                        pt = (_zahl(kante.get(_W + "sz"), 4) or 4) / 8.0
                        format[f"rahmen_{ort}"] = f"{_farbe(kante.get(_W + 'color')) or '#000000'}|{pt:.3f}|einfach"
        roh = self._roh(tcpr, "tcPr", (), original)
        if roh:
            format[E.ROH] = roh
        self.in_tabelle += 1
        try:
            bloecke = self.bloecke(tc)
        finally:
            self.in_tabelle -= 1
        if not bloecke or not isinstance(bloecke[-1], Absatz):
            bloecke.append(Absatz(self.dok.neue_id()))
        return Zelle(bloecke, format)

    # ---- Blöcke ----
    def _sdt_bloecke(self, sdt) -> list:
        """Ein Inhaltssteuerelement zwischen Absätzen (Block): die Absätze darin, jeder mit ``docx_sdt`` (Gruppe, ``w:sdtPr``, ``w:sdtEndPr``)."""
        pr, ende, inhalt = sdt.find(_W + "sdtPr"), sdt.find(_W + "sdtEndPr"), sdt.find(_W + "sdtContent")
        if inhalt is None:
            return []
        bl = self.bloecke(inhalt)
        if any(E.hat_beziehung(x) for x in (pr, ende) if x is not None) or not bl or any(not isinstance(b, Absatz) or "docx_sdt" in b.format for b in bl):
            self.report.warn("Ein Inhaltssteuerelement (mit Verweis, Tabelle oder verschachtelt) wurde als gewöhnlicher Inhalt übernommen; seine Hülle entfällt.")
            return bl
        self.sdt_zaehler += 1
        marke = {"gruppe": self.sdt_zaehler, "pr": E.als_text(pr) if pr is not None else "", "ende": E.als_text(ende) if ende is not None else ""}
        for b in bl:
            b.format["docx_sdt"] = marke
        return bl

    def _textmarke_auf_blockebene(self, kind, n: str) -> None:
        """Textmarke zwischen Absätzen (Anfang vor, Ende nach einem Absatz): wie im Absatz verfolgt; sie umschließt dann den Absatzinhalt. Versteckte (``_…``) bleiben außen vor."""
        if n == "bookmarkStart":
            name = kind.get(_W + "name") or ""
            if not name.startswith("_"):
                self.marken[kind.get(_W + "id")] = [name, False]
        elif n == "bookmarkEnd":
            m = self.marken.pop(kind.get(_W + "id"), None)
            if m is not None and not m[1]:
                self.report.warn(f"Die Textmarke „{m[0]}“ umschließt keinen Text und wurde nicht übernommen.")

    def bloecke(self, eltern) -> list:
        """Blöcke (Absätze, Tabellen) unterhalb des Elements einlesen."""
        aus: list = []
        for kind in eltern:
            n = _name(kind)
            if n == "p":
                aus.append(self.absatz(kind))
            elif n == "tbl":
                aus.extend(self._tabelle_sicher(kind))
            elif n == "sdt":
                aus.extend(self._sdt_bloecke(kind))
            elif n in ("tcPr", "sectPr", "bookmarkStart", "bookmarkEnd", "proofErr"):
                self._textmarke_auf_blockebene(kind, n)
                continue
            else:
                aus.extend(self._fremder_block(kind, n))
        return aus

    def _tabelle_sicher(self, tbl) -> list:
        """Die Tabelle als Block; lässt sie sich nicht abbilden, bleibt ihr Text (eine Zeile je Tabellenzeile, Zellen durch Tabulatoren getrennt)."""
        try:
            return [self.tabelle(tbl)]
        except _Nicht as ex:
            self.in_tabelle = 0
            self.report.warn(f"Eine Tabelle enthielt etwas, das Lunivo nicht abbilden kann ({ex}); ihr Text wurde als Absätze übernommen.")
            zeilen = ["\t".join("".join(t.text or "" for t in tc.iter(_W + "t")) for tc in tr.findall(_W + "tc")) for tr in tbl.iter(_W + "tr")]
            return [Absatz(self.dok.neue_id(), [Lauf(z, {})] if z else []) for z in zeilen] or [Absatz(self.dok.neue_id())]

    def _fremder_block(self, kind, n: str) -> list:
        """Blockelemente ohne eigene Behandlung: Hüllen (Änderungen, Smarttags, eigenes XML) geben ihren Inhalt weiter, alles andere entfällt mit einer Meldung."""
        if n in ("customXml", "ins", "moveTo", "smartTag"):
            return self.bloecke(kind)
        if n not in ("permStart", "permEnd", "bookmarkStart", "bookmarkEnd", "moveFromRangeStart", "moveFromRangeEnd", "moveToRangeStart", "moveToRangeEnd",
                     "commentRangeStart", "commentRangeEnd", "del", "moveFrom"):
            self.report.warn(f"Ein Element der Art „{n}“ zwischen den Absätzen wird nicht dargestellt und wurde nicht übernommen.")
        return []
