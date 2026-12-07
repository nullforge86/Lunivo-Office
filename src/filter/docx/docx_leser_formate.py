"""DOCX-Leser, Teil Formate: wirksames Zeichen- und Absatzformat (Docdefaults, Stilkette, direkte Angaben), die erhaltenen
Eigenschaften (``docx_roh``) und die Stile der Datei als Formatvorlagen des Modells (Absatz, Zeichen, Tabelle)."""
from __future__ import annotations

from core.dokument import Formatvorlage
import filter.docx.docx_erhalt as E
from filter.docx.docx_leser_hilfen import PX_JE_TWIP, _STIL_VORLAGE, _TAB_ART, _TAB_FUELL, _W, _Nicht, _bereinigt, _ppr_dict, _rpr_dict, _val


class LeserFormate:
    """Löst Zeichen- und Absatzformate mit Stilvererbung auf."""
    def _zeichenformat(self, stil_id: str | None, run_stil: str | None, rpr) -> dict:
        """Zeichenformat aus Standard, Stilen und direkten Eigenschaften."""
        f = dict(_rpr_dict(self.stile.rpr0))
        for s in self.stile.kette(stil_id) + self.stile.kette(run_stil):
            f.update(_rpr_dict(s.find(_W + "rPr")))
        f.update(_rpr_dict(rpr))
        if run_stil:
            vorlage = self._zeichenvorlage(run_stil)
            if vorlage:
                f["vorlage"] = vorlage
        roh = self._roh(rpr, "rPr")
        if roh:
            f[E.ROH] = roh
        return _bereinigt(f)

    def _roh(self, eltern, art: str, extra=(), ausser=()) -> list:
        """Die Kinder von ``eltern``, die der Leser nicht abbildet, als XML-Texte (siehe ``docx_erhalt``)."""
        try:
            return E.sammeln(eltern, art, extra, ausser)
        except E.Beziehung as ex:
            raise _Nicht(f"Eigenschaft mit Verweis {ex}") from ex

    def _stilkette_xml(self, stil_id: str) -> list:
        """Der Stil und seine Basisstile (der allgemeinste zuerst) als XML-Texte."""
        return [E.als_text(e) for e in self.stile.kette(stil_id)]

    def _zeichenvorlage(self, stil_id: str) -> str | None:
        """Ein Zeichenstil der Datei als ``Formatvorlage`` der Art ``zeichen`` (einmal je Stil); ``None`` für den Standard-Absatzstil und unbekannte Stile."""
        if stil_id in self.vorlagen_eigen:
            return self.vorlagen_eigen[stil_id]
        e = self.stile.nach_id.get(stil_id)
        if e is None or e.get(_W + "type") != "character" or e.get(_W + "default") in ("1", "true"):
            return None
        name = _val(e.find(_W + "name")) or stil_id
        basis_id = _val(e.find(_W + "basedOn"))
        basis = (self._zeichenvorlage(basis_id) or "") if basis_id else ""
        self.dok.vorlagen[name] = Formatvorlage(name, "zeichen", basis, "", 0, _bereinigt(_rpr_dict(e.find(_W + "rPr"))), {},
                                                {"docx_stil_id": stil_id, "docx_stil_xml": self._stilkette_xml(stil_id)})
        self.vorlagen_eigen[stil_id] = name
        return name

    def _tabellenvorlage(self, stil_id: str | None) -> str | None:
        """Ein Tabellenstil der Datei als ``Formatvorlage`` der Art ``tabelle`` (einmal je Stil); der Standardtabellenstil gilt als keiner."""
        if not stil_id:
            return None
        if stil_id in self.vorlagen_eigen:
            return self.vorlagen_eigen[stil_id]
        e = self.stile.nach_id.get(stil_id)
        if e is None or e.get(_W + "type") != "table" or e.get(_W + "default") in ("1", "true"):
            return None
        name = _val(e.find(_W + "name")) or stil_id
        basis_id = _val(e.find(_W + "basedOn"))
        basis = (self._tabellenvorlage(basis_id) or "") if basis_id else ""
        self.dok.vorlagen[name] = Formatvorlage(name, "tabelle", basis, "", 0, _bereinigt(_rpr_dict(e.find(_W + "rPr"))), {},
                                                {"docx_stil_id": stil_id, "docx_stil_xml": self._stilkette_xml(stil_id)})
        self.vorlagen_eigen[stil_id] = name
        return name

    def _absatzformat(self, stil_id: str | None, ppr) -> tuple[dict, dict]:
        """Wirksames Absatzformat (Docdefaults, Stilkette, direkte Angaben) und die direkten Angaben allein. Tabulatoren der Stufen werden vereinigt, ``clear`` entfernt einen."""
        tabs: dict = {}

        def aufnehmen(d: dict) -> None:
            """Werte inklusive Tabstopps in das Format übernehmen."""
            for pos, art, fuell in d.pop("_tabs", ()):
                if art == "clear":
                    tabs.pop(pos, None)
                elif art in _TAB_ART:
                    tabs[pos] = (_TAB_ART[art], _TAB_FUELL.get(fuell or "", ""))

        f = _ppr_dict(self.stile.ppr0)
        aufnehmen(f)
        for s in self.stile.kette(stil_id):
            d = _ppr_dict(s.find(_W + "pPr"))
            aufnehmen(d)
            f.update(d)
        direkt = _ppr_dict(ppr)
        aufnehmen(direkt)
        f.update(direkt)
        if tabs:
            f["tabstopps"] = [[pos * PX_JE_TWIP, art, ""] for pos, (art, _fuell) in sorted(tabs.items())]
            fuell = next((fu for _a, fu in (v for _p, v in sorted(tabs.items())) if fu), "")
            if fuell:
                f["tabfuell"] = fuell
        return f, direkt

    def _vorlage(self, stil_id: str) -> str | None:
        """Eine eigene Formatvorlage der Datei als ``Formatvorlage`` des Modells (einmal je Stil); ``None`` bei Zeichen- und Tabellenstilen."""
        if stil_id in self.vorlagen_eigen:
            return self.vorlagen_eigen[stil_id]
        e = self.stile.nach_id.get(stil_id)
        if e is None or e.get(_W + "type") != "paragraph":
            return None
        name = _val(e.find(_W + "name")) or stil_id
        if name in self.dok.vorlagen or name.lower() in ("normal", "standard"):
            return None
        basis_id = _val(e.find(_W + "basedOn"))
        basis = "Standard"
        if basis_id and basis_id != self.standard_stil:
            basis = _STIL_VORLAGE.get(basis_id.lower()) or self._vorlage(basis_id) or "Standard"
        absatz = _ppr_dict(e.find(_W + "pPr"))
        absatz.pop("_num", None)
        absatz.pop("_tabs", None)
        ppr_stil = e.find(_W + "pPr")
        zusatz = {}
        roh_p = self._roh(ppr_stil, "pPr", {"pBdr"} if absatz.get("rahmen") else ())
        roh_r = self._roh(e.find(_W + "rPr"), "rPr")
        if roh_p:
            zusatz["docx_roh_ppr"] = roh_p
        if roh_r:
            zusatz["docx_roh_rpr"] = roh_r
        self.dok.vorlagen[name] = Formatvorlage(name, "absatz", basis, "", 0, _bereinigt(_rpr_dict(e.find(_W + "rPr"))), _bereinigt(absatz), zusatz)
        self.vorlagen_eigen[stil_id] = name
        self.vorlagen = True
        return name
