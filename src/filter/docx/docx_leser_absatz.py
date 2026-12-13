"""DOCX-Leser, Teil Absatz: der Inhalt eines Absatzes (Läufe, Verweise, Felder, Textmarken, Kommentarbereiche, Änderungen,
Inhaltssteuerelemente im Text) und der Absatz selbst mit Format, Vorlage und Liste."""
from __future__ import annotations

from core.dokument import Absatz, Lauf, normalisiere
import filter.docx.docx_erhalt as E
import filter.docx.docx_formen as F
from filter.docx.docx_leser_hilfen import _R, _STIL_VORLAGE, _W, _Nicht, _bereinigt, _name, _val, _zahl
from filter.docx.docx_rahmen import absatzrahmen_aus_xml
from filter.docx.docx_schutz import ist_freigegeben

INITIALE_ZEILEN = 3                       # Höhe der Initiale in Zeilen, wenn die Datei keine nennt
MM_JE_ZOLL = 25.4
TWIP_JE_ZOLL = 1440


class LeserAbsatz:
    """Liest Absätze mit Läufen, Feldern und Rahmen aus einem DOCX."""
    def _laeufe(self, absatz_el, stil_id: str | None, aus: list) -> None:
        """Läufe und Unterelemente des Absatzes einlesen."""
        for kind in absatz_el:
            n = _name(kind)
            if n == "pPr" or n == "proofErr":
                continue
            if n == "sdt":
                self._sdt_laeufe(kind, stil_id, aus)
                continue
            if n == "commentRangeStart":
                self.offene_kommentare.append(kind.get(_W + "id"))
                continue
            if n == "commentRangeEnd":
                if kind.get(_W + "id") in self.offene_kommentare:
                    self.offene_kommentare.remove(kind.get(_W + "id"))
                continue
            if n == "bookmarkStart":
                name = kind.get(_W + "name") or ""
                if not name.startswith("_"):                     # versteckte Textmarken (``_GoBack``, ``_Toc…``) bleiben außen vor
                    self.marken[kind.get(_W + "id")] = [name, False]
                continue
            if n == "bookmarkEnd":
                m = self.marken.pop(kind.get(_W + "id"), None)
                if m is not None and not m[1]:
                    self.report.warn(f"Die Textmarke „{m[0]}“ umschließt keinen Text und wurde nicht übernommen.")
                continue
            if n in ("ins", "del"):
                marke = {"aenderung": n, "autor": kind.get(_W + "author") or "", "datum": kind.get(_W + "date") or ""}
                for r in kind:
                    if _name(r) == "r":
                        self._lauf(r, stil_id, aus, None, marke)
                    elif _name(r) != "proofErr":
                        raise _Nicht(f"Inhalt einer Änderung {_name(r)}")
                continue
            if n == "fldSimple":
                if self.feld is not None:
                    raise _Nicht("verschachteltes Feld")
                self.feld = {"instr": (kind.get(_W + "instr") or "").strip(), "phase": "ergebnis"}
                for r in kind:
                    if _name(r) == "r":
                        self._lauf(r, stil_id, aus, None)
                    elif _name(r) not in ("proofErr",):
                        raise _Nicht(f"Feldinhalt {_name(r)}")
                self.feld = None
                continue
            if n == "r":
                self._lauf(kind, stil_id, aus, None)
            elif n == "hyperlink":
                ziel = kind.get(_R + "id")
                if kind.get(_W + "anchor"):
                    link = "#" + kind.get(_W + "anchor")
                else:
                    link = self.d.part.rels[ziel].target_ref if ziel in self.d.part.rels else None
                if not link:
                    raise _Nicht("Verweis ohne Ziel")
                for r in kind:
                    if _name(r) == "r":
                        self._lauf(r, stil_id, aus, link)
                    elif _name(r) not in ("proofErr", "bookmarkStart", "bookmarkEnd"):
                        raise _Nicht(f"Verweisinhalt {_name(r)}")
            else:
                raise _Nicht(f"Absatzinhalt {n}")

    def _sdt_laeufe(self, sdt, stil_id: str | None, aus: list) -> None:
        """Ein Inhaltssteuerelement im Text: die Läufe darin tragen ``docx_sdt`` (Gruppe und ``w:sdtPr``); der Schreiber fasst gleiche Gruppen wieder zusammen."""
        pr, inhalt = sdt.find(_W + "sdtPr"), sdt.find(_W + "sdtContent")
        if inhalt is None or (pr is not None and E.hat_beziehung(pr)):
            raise _Nicht("Inhaltssteuerelement im Text")
        innen: list = []
        self._laeufe(inhalt, stil_id, innen)
        if not innen:
            raise _Nicht("leeres Inhaltssteuerelement im Text")
        self.sdt_zaehler += 1
        marke = {"gruppe": self.sdt_zaehler, "pr": E.als_text(pr) if pr is not None else ""}
        for x in innen:
            if "docx_sdt" in x.format:
                raise _Nicht("verschachteltes Inhaltssteuerelement")
            x.format = {**x.format, "docx_sdt": marke}
        aus.extend(innen)

    def _lauf(self, r, stil_id: str | None, aus: list, link: str | None, marke: dict | None = None) -> None:
        """Lauf mit Format einlesen."""
        rpr = r.find(_W + "rPr")
        f = self._zeichenformat(stil_id, _val(rpr.find(_W + "rStyle")) if rpr is not None else None, rpr)
        if marke:
            f.update(marke)
        if link:
            f["link"] = link
        if self.offene_kommentare:
            f["kommentar"] = self._kommentar_id(self.offene_kommentare[-1])
        if self.marken:
            f["anker"] = tuple(sorted(m[0] for m in self.marken.values()))
        vorher = self._laenge(aus)
        for kind in r:
            n = _name(kind)
            if n == "rPr" or n in ("lastRenderedPageBreak", "softHyphen", "commentReference"):
                continue
            if n == "fldChar":
                art = _val(kind, "fldCharType")
                if art == "begin":
                    if kind.find(_W + "ffData") is not None:
                        raise _Nicht("Formularfeld (w:ffData)")                  # Textfeld, Kontrollkästchen und Liste der älteren Formulare: der bisherige Weg
                    if self.feld is not None:
                        raise _Nicht("verschachteltes Feld")
                    self.feld = {"instr": "", "phase": "instr"}
                elif art == "separate":
                    if self.feld is None:
                        raise _Nicht("Feldtrenner ohne Anfang")
                    self.feld["phase"], self.feld["instr"] = "ergebnis", self.feld["instr"].strip()
                elif art == "end":
                    if self.feld is None or self.feld["phase"] != "ergebnis":
                        raise _Nicht("Feld ohne Ergebnis")
                    self.feld = None
                else:
                    raise _Nicht("Feldzeichen")
                continue
            if n == "instrText":
                if self.feld is None or self.feld["phase"] != "instr":
                    raise _Nicht("Feldanweisung außerhalb eines Feldes")
                self.feld["instr"] += kind.text or ""
                continue
            if self.feld is not None and self.feld["phase"] == "instr":
                continue                                        # zwischen Anfang und Trenner steht nur die Anweisung
            if self.feld is not None and n in ("t", "delText", "tab", "br", "cr"):
                f = {**f, "feld": self.feld["instr"]}
            if n == "footnoteReference":
                self._note(kind, "f", {k: v for k, v in f.items() if k != "kommentar"}, aus)
                continue
            if n == "endnoteReference":
                self._note(kind, "e", {k: v for k, v in f.items() if k != "kommentar"}, aus)
                continue
            if n in ("footnoteRef", "endnoteRef"):
                continue
            if n in ("t", "delText"):
                self._text(kind.text or "", f, aus)
            elif n == "tab":
                self._text("\t", f, aus)
            elif n == "br":
                if _val(kind, "type") in (None, "textWrapping"):
                    self._text(" ", f, aus)
                else:                                                           # Seiten- oder Spaltenumbruch mitten im Absatz: an seiner Stelle als Zeilenwechsel-Zeichen mit dem Zeichenformat ``umbruch``
                    self._text(" ", {**f, "umbruch": "seite" if _val(kind, "type") == "page" else "spalte"}, aus)
            elif n == "cr":
                self._text(" ", f, aus)
            elif n == "noBreakHyphen":
                self._text("‑", f, aus)
            elif n == "drawing":
                self._oder_roh(kind, aus, lambda kind=kind: self._zeichnung(kind, aus))
            elif n == "AlternateContent":
                self._oder_roh(kind, aus, lambda kind=kind: self._alternativinhalt(kind, aus))
            elif n == "pict":
                self._oder_roh(kind, aus, lambda kind=kind: aus.append(self._vml_textfeld(kind)))
            else:
                raise _Nicht(f"Laufinhalt {n}")
        if self._laenge(aus) > vorher:
            for m in self.marken.values():
                m[1] = True

    @staticmethod
    def _laenge(aus: list) -> int:
        """Länge der bisherigen Inhalte; ein Objekt zählt als ein Zeichen."""
        return sum(len(x.text) if isinstance(x, Lauf) else 1 for x in aus)

    @staticmethod
    def _text(text: str, f: dict, aus: list) -> None:
        """Textlänge der bisherigen Inhalte."""
        if not text:
            return
        if aus and isinstance(aus[-1], Lauf) and aus[-1].format == f:
            aus[-1].text += text
        else:
            aus.append(Lauf(text, dict(f)))

    def initiale_lesen(self, p) -> dict | None:
        """Ein Absatz mit ``w:framePr w:dropCap`` ist der große Buchstabe einer Initiale: → ``{"art", "zeilen", "schrift", "abstand_mm", "text"}``;
        sonst ``None``. Der Buchstabe gehört dem folgenden Absatz (``absatz`` setzt ihn dort wieder vorn an)."""
        ppr = p.find(_W + "pPr")
        rahmen = ppr.find(_W + "framePr") if ppr is not None else None
        art = rahmen.get(_W + "dropCap") if rahmen is not None else None
        text = "".join(t.text or "" for t in p.iter(_W + "t"))
        if art not in ("drop", "margin") or not text:
            return None
        schrift = ""
        for r in p.iter(_W + "r"):
            fonts = r.find(f"{_W}rPr/{_W}rFonts")
            if fonts is not None:
                schrift = fonts.get(_W + "ascii") or ""
                break
        try:
            zeilen = int(rahmen.get(_W + "lines") or INITIALE_ZEILEN)
            abstand = float(rahmen.get(_W + "hSpace") or 0) / TWIP_JE_ZOLL * MM_JE_ZOLL
        except ValueError:
            zeilen, abstand = INITIALE_ZEILEN, 0.0
        return {"art": "rand" if art == "margin" else "text", "zeilen": max(2, min(10, zeilen)), "schrift": schrift, "abstand_mm": abstand, "text": text}

    def absatz(self, p, ende_ok: bool = False) -> Absatz:
        """Absatz mit Format und Inhalten einlesen."""
        ppr = p.find(_W + "pPr")
        if ppr is not None and ppr.find(_W + "sectPr") is not None and not ende_ok:
            self.report.warn("Ein Abschnittswechsel innerhalb einer Tabelle oder eines Rahmens wurde nicht übernommen.")
        stil_id = _val(ppr.find(_W + "pStyle")) if ppr is not None else None
        stil_id = stil_id or self.standard_stil
        format, direkt = self._absatzformat(stil_id, ppr)
        num = format.pop("_num", None)
        direkt.pop("_num", None)
        inhalte: list = []
        self.frei = []
        neue_seite, self.umbruch_naechster = self.umbruch_naechster, False
        try:
            self._laeufe(p, stil_id, inhalte)
        except _Nicht as ex:                                          # nicht abbildbarer Inhalt: nur der Text des Absatzes bleibt, der Verlust steht im Bericht
            inhalte.clear()
            self.frei, self.feld, self.offene_kommentare = [], None, []
            self.report.warn(f"Ein Absatz enthielt etwas, das Lunivo nicht abbilden kann ({ex}); nur sein Text wurde übernommen.")
            try:
                f = self._zeichenformat(stil_id, None, None)
            except Exception:                                        # noqa: BLE001 — ohne Zeichenformat bleibt es beim Standard
                f = {}
            self._text("".join(t.text or "" for t in p.iter(_W + "t")), f, inhalte)
        ini, self.initiale_wartet = self.initiale_wartet, None
        if ini is not None:                                           # der große Buchstabe des vorigen Absatzes steht wieder am Anfang dieses Absatzes
            vorn: list = []
            self._text(ini["text"], self._zeichenformat(stil_id, None, None), vorn)
            inhalte[:0] = vorn
            format["initiale"] = {k: v for k, v in ini.items() if k != "text"}
        if neue_seite:
            format["seitenumbruch_vor"] = True
        if self.feld is not None:                                     # Feld reicht über das Ende des Absatzes: sein bisheriger Text bleibt, das Feld endet hier
            self.report.warn("Ein Feld, das über mehrere Absätze reicht, wurde am Ende des Absatzes beendet.")
            self.feld = None
        liste_id, ebene = None, 0
        if num and num[0] not in (None, "0"):
            try:
                liste_id, ebene = self._liste(num[0]), int(_zahl(num[1], 0) or 0)
            except _Nicht:                                             # Nummerierung ohne Definition in der Datei: der Absatz bleibt ohne Liste
                liste_id, ebene = None, 0
                self.report.warn("Eine Nummerierung ohne Definition in der Datei wurde nicht übernommen.")
            for k in ("einzug_links", "einzug_erste"):                      # Einzug und Hängen kommen aus der Liste, sofern der Absatz sie nicht selbst setzt
                if k not in direkt:
                    format.pop(k, None)
        format = _bereinigt(format)
        bdr = ppr.find(_W + "pBdr") if ppr is not None else None
        try:
            roh = self._roh(ppr, "pPr", {"pBdr"} if bdr is not None and absatzrahmen_aus_xml(bdr) else ())
        except _Nicht:                                                 # Eigenschaften mit Verweis auf andere Teile lassen sich nicht aufbewahren
            roh = []
            self.report.warn("Eine Absatzeigenschaft mit Verweis auf einen anderen Dateiteil wurde nicht übernommen.")
        if roh:
            format[E.ROH] = roh
        if stil_id and stil_id.lower() in _STIL_VORLAGE:
            format["vorlage"] = _STIL_VORLAGE[stil_id.lower()]
            self.vorlagen = True
        elif stil_id and stil_id != self.standard_stil and self._vorlage(stil_id):
            format["vorlage"] = self._vorlage(stil_id)
        if ist_freigegeben(p):
            format["frei"] = True
        seq = next((str(x.format["feld"]).split() for x in inhalte if isinstance(x, Lauf) and str(x.format.get("feld", "")).upper().startswith("SEQ ")), None)
        if seq and len(seq) > 1:                                      # ein Absatz mit Feld „SEQ Abbildung …“ ist eine Beschriftung (wie in Word fürs Abbildungsverzeichnis)
            format["beschriftung"] = seq[1]
        rpr_marke = ppr.find(_W + "rPr") if ppr is not None else None
        a = Absatz(self.dok.neue_id(), normalisiere(inhalte), format, self._zeichenformat(stil_id, None, rpr_marke), liste_id, max(0, min(8, ebene)))
        for o in self.frei:
            o.anker = a.id
            self.dok.objekte[o.id] = o
        self.frei = []
        return a
