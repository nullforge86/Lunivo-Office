"""DOCX: Formen und Textfelder schreiben – das Zeichnungselement neu bauen und Größe und Lage in ein erhaltenes Element setzen."""
from __future__ import annotations

from core.geometrie import katalog_norm, katalog_zeichnet
from filter.docx.docx_namensraeume import EMU_JE_PX, FORM_URI, GEOMETRIE_UMGEKEHRT, NS, _A, _WP
from filter.docx.docx_erhalt import W_NS
from filter.docx.docx_fuellung import custgeom_xml, fuellung_xml, linie_xml, schatten_xml


def _emu(px) -> int:
    """Pixel in EMU."""
    return int(round(float(px) * EMU_JE_PX))


def _absatz_xml(zeile: str, innen: dict) -> str:
    """Absatz der Form als XML."""
    from xml.sax.saxutils import escape
    rpr = ""
    if innen.get("schrift"):
        s = escape(str(innen["schrift"]), {'"': "&quot;"})
        rpr += f'<w:rFonts w:ascii="{s}" w:hAnsi="{s}" w:cs="{s}"/>'
    if innen.get("fett"):
        rpr += "<w:b/>"
    if innen.get("kursiv"):
        rpr += "<w:i/>"
    farbe = str(innen.get("farbe") or "")
    if len(farbe) == 7 and farbe.startswith("#"):
        rpr += f'<w:color w:val="{farbe[1:].upper()}"/>'
    if innen.get("pt"):
        rpr += f'<w:sz w:val="{int(round(float(innen["pt"]) * 2))}"/>'
    return f'<w:p><w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(zeile)}</w:t></w:r></w:p>'


def _fuellung_xml(fuell: str) -> str:
    """Füllung als XML."""
    return f'<a:solidFill><a:srgbClr val="{fuell[1:].upper()}"/></a:solidFill>' if len(fuell) == 7 and fuell.startswith("#") else "<a:noFill/>"


def _linie_xml(linie: str, strich: float) -> str:
    """Linie als XML."""
    if len(linie) == 7 and linie.startswith("#"):
        return f'<a:ln w="{_emu(strich or 1.0)}"><a:solidFill><a:srgbClr val="{linie[1:].upper()}"/></a:solidFill></a:ln>'
    return "<a:ln><a:noFill/></a:ln>"


def zeichnung_neu(art: str, breite: float, hoehe: float, daten: dict, nummer: int, hinter: bool | None = None, bild_rid=None) -> str:
    """XML-Text einer neuen ``w:drawing`` (Form oder Textfeld) ohne Verankerung: das Ergebnis enthält ``wp:inline``; ``zu_anker`` macht daraus die Verankerung."""
    from xml.sax.saxutils import escape
    innen = daten.get("daten") if isinstance(daten.get("daten"), dict) else {}
    rot = int(round(float(daten.get("dreh", 0) or 0) * 60000)) % 21600000
    transform = f' rot="{rot}"' if rot else ""
    transform += ' flipH="1"' if daten.get("flipH") else ""
    transform += ' flipV="1"' if daten.get("flipV") else ""
    rand = daten.get("rand") if isinstance(daten.get("rand"), dict) else {}
    fuell_voll = daten.get("fuell") if isinstance(daten.get("fuell"), dict) and daten.get("fuell") else None
    fuell = (daten.get("fuell") or {}).get("farbe", "") if isinstance(daten.get("fuell"), dict) else ""
    if art == "form":
        prst = innen.get("docx_geometrie") or GEOMETRIE_UMGEKEHRT.get(str(innen.get("form", "rechteck")).casefold(), "rect")
        fuell = fuell or str(innen.get("fuell") or "")
        linie, strich = rand.get("farbe") or str(innen.get("linie") or ""), float(rand.get("b") or innen.get("strich") or 0)
        text = str(innen.get("text") or "")
        kasten = ""
    else:
        prst = "rect"
        linie, strich = rand.get("farbe", ""), float(rand.get("b") or 0)
        text = str(innen.get("text") or "")
        kasten = ' txBox="1"'
    absaetze = "".join(_absatz_xml(z, innen) for z in (text.split("\n") if text else [""]))
    ins = innen.get("innen")
    insets = ""
    if isinstance(ins, (list, tuple)) and len(ins) == 4:
        insets = " " + " ".join(f'{k}="{_emu(v)}"' for k, v in zip(("lIns", "tIns", "rIns", "bIns"), ins))
    txbx = f"<wps:txbx><w:txbxContent>{absaetze}</w:txbxContent></wps:txbx>" if (text or art == "textfeld") else ""
    alt = escape(str(daten.get("alt") or ""), {'"': "&quot;"})
    cx, cy = _emu(breite), _emu(hoehe)
    bezeichnung = "Textfeld" if art == "textfeld" else "Form"
    name, adj = str(innen.get("form") or "rechteck"), innen.get("adj")
    norm = katalog_norm(name, adj) if art == "form" and katalog_zeichnet(name, adj) else innen.get("pfad_norm")   # Katalogform: Umriss vom Kern
    geometrie = custgeom_xml(norm) if norm else f'<a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>'
    fuellung = fuellung_xml(fuell_voll or fuell, bild_rid)
    umriss = linie_xml(linie, strich, str(rand.get("art") or "einfach"), str(innen.get("pfeil") or ""))
    schatten = schatten_xml(daten["schatten"]) if isinstance(daten.get("schatten"), dict) else ""
    return (f'<w:drawing xmlns:w="{W_NS}" xmlns:wp="{NS["wp"]}" xmlns:a="{NS["a"]}" xmlns:wps="{NS["wps"]}"><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:docPr id="{nummer}" name="{bezeichnung} {nummer}" descr="{alt}"/>'
            f'<wp:cNvGraphicFramePr/><a:graphic><a:graphicData uri="{FORM_URI}"><wps:wsp><wps:cNvSpPr{kasten}/><wps:spPr><a:xfrm{transform}><a:off x="0" y="0"/>'
            f'<a:ext cx="{cx}" cy="{cy}"/></a:xfrm>{geometrie}{fuellung}{umriss}{schatten}</wps:spPr>'
            f'{txbx}<wps:bodyPr rot="0" vert="horz" wrap="square"{insets} anchor="t" anchorCtr="0"><a:noAutofit/></wps:bodyPr></wps:wsp></a:graphicData></a:graphic></wp:inline></w:drawing>')


def groesse_setzen(drawing, breite: float, hoehe: float, nummer: int) -> None:
    """Größe (``wp:extent`` und ``a:ext``) und Kennung (``wp:docPr/@id``) einer erhaltenen Zeichnung auf die Werte des Modells setzen."""
    cx, cy = str(_emu(breite)), str(_emu(hoehe))
    for huelle in drawing:
        ext = huelle.find(_WP + "extent")
        if ext is not None:
            ext.set("cx", cx)
            ext.set("cy", cy)
        docpr = huelle.find(_WP + "docPr")
        if docpr is not None:
            docpr.set("id", str(nummer))
    for e in drawing.iter(_A + "ext"):
        if e.get("cx") is not None:
            e.set("cx", cx)
            e.set("cy", cy)
