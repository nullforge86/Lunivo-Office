"""DOCX: Gruppen (``wpg:wgp``) in ihre Einzelteile zerlegen (ohne Qt)."""
from __future__ import annotations

from filter.docx.docx_erhalt import Beziehung, W_NS
from filter.docx.docx_namensraeume import EMU_JE_PX, FORM_URI, NS, _A, _WPS
from lxml import etree
from filter.docx.docx_formen import form_aus_zeichnung


GRUPPE_URI = "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
_WPG = "{" + GRUPPE_URI + "}"


_PIC = "{http://schemas.openxmlformats.org/drawingml/2006/picture}"
_R_EMBED = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"


def ist_gruppe(drawing) -> bool:
    """Wahr, wenn die Zeichnung eine Gruppe ist."""
    gd = drawing.find(f".//{_A}graphicData")
    return gd is not None and gd.get("uri", "") == GRUPPE_URI


def _xfrm(el):
    """(off x, off y, ext cx, ext cy, chOff x, chOff y, chExt cx, chExt cy) in EMU; fehlende Angaben als ``None``."""
    xf = el.find(_A + "xfrm") if el is not None else None
    if xf is None:
        return None
    def paar(name, a, b):
        """Zahlenpaar eines Attributs."""
        e = xf.find(_A + name)
        return (float(e.get(a) or 0), float(e.get(b) or 0)) if e is not None else (None, None)
    (ox, oy), (cx, cy), (kx, ky), (kcx, kcy) = paar("off", "x", "y"), paar("ext", "cx", "cy"), paar("chOff", "x", "y"), paar("chExt", "cx", "cy")
    return ox, oy, cx, cy, kx, ky, kcx, kcy


def gruppe_elemente(drawing, bild_holen, thema: dict | None = None, stile=None) -> list[dict]:
    """Die Teile einer Gruppe (Formen, Textfelder, Bilder, verschachtelte Gruppen) als flache Liste in Zeichenreihenfolge: je Teil
    ``{"art", "x", "y", "b", "h", "ressource", "angabe"}`` mit Lage und Größe in Bildpunkten, gemessen von der linken oberen Ecke der Gruppe.
    ``bild_holen(rId)`` liefert den Schlüssel der Bildressource oder ``None``. Teile, die sich nicht abbilden lassen, fehlen in der Liste."""
    gd = drawing.find(f".//{_A}graphicData")
    wgp = gd.find(_WPG + "wgp") if gd is not None else None
    if wgp is None:
        return []
    aus: list[dict] = []
    xf = _xfrm(wgp.find(_WPG + "grpSpPr"))
    if xf is None:
        return []
    _ox, _oy, cx, cy, kx, ky, kcx, kcy = xf
    sx = (cx / kcx) if kcx else 1.0
    sy = (cy / kcy) if kcy else 1.0
    _gruppe_lesen(wgp, (sx, -(kx or 0.0) * sx, sy, -(ky or 0.0) * sy), aus, bild_holen, thema, stile)
    return aus


def _gruppe_lesen(gruppe, affin, aus: list, bild_holen, thema=None, stile=None) -> None:
    """Gruppe samt Unterformen einlesen."""
    ax, bx, ay, by = affin
    for kind in gruppe:
        tag = etree.QName(kind).localname if isinstance(kind.tag, str) else ""
        if tag == "grpSp":
            xf = _xfrm(kind.find(_WPG + "grpSpPr"))
            if xf is None:
                continue
            ox, oy, cx, cy, kx, ky, kcx, kcy = xf
            sx = (cx / kcx) if kcx else 1.0
            sy = (cy / kcy) if kcy else 1.0
            neu = (ax * sx, ax * (ox - (kx or 0.0) * sx) + bx, ay * sy, ay * (oy - (ky or 0.0) * sy) + by)
            _gruppe_lesen(kind, neu, aus, bild_holen, thema, stile)
        elif tag in ("wsp", "pic"):
            sp = kind.find(_WPS + "spPr") if tag == "wsp" else kind.find(_PIC + "spPr")
            xf = _xfrm(sp)
            if xf is None or xf[2] is None:
                continue
            ox, oy, cx, cy = xf[:4]
            x, y, b, h = (ax * ox + bx) / EMU_JE_PX, (ay * oy + by) / EMU_JE_PX, ax * cx / EMU_JE_PX, ay * cy / EMU_JE_PX
            if tag == "pic":
                blip = kind.find(f".//{_A}blip")
                schluessel = bild_holen(blip.get(_R_EMBED)) if blip is not None and blip.get(_R_EMBED) else None
                if schluessel:
                    aus.append({"art": "bild", "x": x, "y": y, "b": b, "h": h, "ressource": schluessel, "angabe": {}})
                continue
            teil = _teil_zeichnung(kind, cx, cy)
            try:
                d = form_aus_zeichnung(teil, teil[0], thema, bild_holen, stile)
            except (Beziehung, ValueError):
                continue
            d["daten"].pop("docx_roh", None)
            aus.append({"art": d["art"], "x": x, "y": y, "b": b, "h": h, "ressource": "", "angabe": d["daten"]})


def _teil_zeichnung(wsp, cx: float, cy: float):
    """Eine Form aus der Gruppe als eigenständige Zeichnung verpacken, damit ``form_aus_zeichnung`` sie lesen kann."""
    import copy
    zeichnung = etree.fromstring(
        f'<w:drawing xmlns:w="{W_NS}" xmlns:wp="{NS["wp"]}" xmlns:a="{NS["a"]}"><wp:inline><wp:extent cx="{int(cx)}" cy="{int(cy)}"/><wp:docPr id="1" name="Teil"/>'
        f'<a:graphic><a:graphicData uri="{FORM_URI}"/></a:graphic></wp:inline></w:drawing>')
    zeichnung.find(f".//{_A}graphicData").append(copy.deepcopy(wsp))
    return zeichnung
