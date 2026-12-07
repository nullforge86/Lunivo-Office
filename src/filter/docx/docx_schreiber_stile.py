"""DOCX-Schreiber, Teil Stile: die eingebauten Vorlagen des Modells auf die Word-Stile übertragen und eigene Absatzvorlagen als
Word-Stile anlegen."""
from __future__ import annotations

import filter.docx.docx_erhalt as E
from filter.docx.docx_schreiber_hilfen import PT_JE_PX, _STIL, _ZEICHEN, _Nicht, _StilHuelle, _farbe, _themenschrift_entfernen


class SchreiberStile:
    """Überträgt Formatvorlagen auf die Word-Stile."""
    def stile(self) -> None:
        """Die Eigenschaften der benutzten eingebauten Vorlagen aus dem Modell auf die Word-Stile übertragen."""
        from docx.shared import Pt, RGBColor
        std = self.dok.standardformat
        normal = self.d.styles["Normal"]
        if std.get("schrift"):
            normal.font.name = str(std["schrift"])
            _themenschrift_entfernen(normal)
        if std.get("groesse_pt"):
            normal.font.size = Pt(float(std["groesse_pt"]))
        for name, v in self.dok.vorlagen.items():
            if name not in _STIL or name == "Standard":
                continue
            try:
                stil = self.d.styles[_STIL[name]]
            except KeyError:
                continue
            z, a = v.zeichen, v.absatz
            if z.get("schrift"):
                stil.font.name = str(z["schrift"] if isinstance(z["schrift"], str) else z["schrift"][0])
            elif std.get("schrift"):
                stil.font.name = str(std["schrift"])
            _themenschrift_entfernen(stil)
            if z.get("groesse_pt"):
                stil.font.size = Pt(float(z["groesse_pt"]))
            stil.font.bold = bool(z.get("fett"))
            stil.font.italic = bool(z.get("kursiv"))
            if _farbe(z.get("farbe")):
                stil.font.color.rgb = RGBColor.from_string(_farbe(z["farbe"]))
            else:
                stil.font.color.rgb = RGBColor(0, 0, 0)
            if a.get("abstand_vor") is not None:
                stil.paragraph_format.space_before = Pt(float(a["abstand_vor"]) * PT_JE_PX)
            if a.get("abstand_nach") is not None:
                stil.paragraph_format.space_after = Pt(float(a["abstand_nach"]) * PT_JE_PX)

    def _eigener_stil(self, name: str) -> str:
        """Eine eigene Absatzvorlage des Modells als Word-Stil anlegen (einmal) und ihren Namen geben."""
        if name in self._eigene_stile:
            return name
        from docx.enum.style import WD_STYLE_TYPE
        from docx.shared import Pt, RGBColor
        v = self.dok.vorlagen.get(name)
        if v is None or v.art != "absatz":
            raise _Nicht("Formatvorlage fehlt")
        try:
            stil = self.d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        except ValueError:                                              # der Name gehört schon einem Stil der Vorlage
            stil = self.d.styles[name]
        self._eigene_stile.add(name)
        basis = v.basis or "Standard"
        stil.base_style = self.d.styles["Normal" if basis == "Standard" else (_STIL[basis] if basis in _STIL else self._eigener_stil(basis))]
        z = v.zeichen
        for k in z:
            if k not in _ZEICHEN:
                raise _Nicht(f"Zeichenformat {k} einer Vorlage")
        if z.get("schrift"):
            stil.font.name = str(z["schrift"] if isinstance(z["schrift"], str) else z["schrift"][0])
            _themenschrift_entfernen(stil)
        if z.get("groesse_pt"):
            stil.font.size = Pt(float(z["groesse_pt"]))
        for name_z, ziel in (("fett", "bold"), ("kursiv", "italic"), ("unterstrichen", "underline"), ("durchgestrichen", "strike")):
            if z.get(name_z):
                setattr(stil.font, ziel, True)
        if _farbe(z.get("farbe")):
            stil.font.color.rgb = RGBColor.from_string(_farbe(z["farbe"]))
        self._absatzformat(_StilHuelle(stil), {k: x for k, x in v.absatz.items() if k != "vorlage"})
        if v.zusatz.get("docx_roh_ppr"):
            E.einsetzen(stil.element.get_or_add_pPr(), v.zusatz["docx_roh_ppr"], "pPr")
        if v.zusatz.get("docx_roh_rpr"):
            E.einsetzen(stil.element.get_or_add_rPr(), v.zusatz["docx_roh_rpr"], "rPr")
        return name
