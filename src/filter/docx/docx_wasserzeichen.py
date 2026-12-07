"""DOCX: Wasserzeichen (VML im Kopfbereich) zwischen XML und ``PageSettings.watermark`` (ohne Qt)."""
from __future__ import annotations

from filter.docx.docx_namensraeume import NS, _x
from filter.docx.docx_erhalt import W_NS


_VML_FARBEN = {"silver": "#c0c0c0", "gray": "#808080", "grey": "#808080", "black": "#000000", "white": "#ffffff", "red": "#ff0000", "blue": "#0000ff", "green": "#008000",
               "yellow": "#ffff00", "lightgray": "#d3d3d3", "lightgrey": "#d3d3d3"}


def ist_wasserzeichen(pict) -> bool:
    """Wahr, wenn das Bild ein Wasserzeichen ist."""
    return any((s.get("id") or "").startswith("PowerPlusWaterMarkObject") for s in _x(pict, ".//v:shape"))


def wasserzeichen_aus_xml(pict) -> dict | None:
    """``w:pict`` mit einer Textform „PowerPlusWaterMarkObject“ → ``PageSettings.watermark``; ``None`` für Bild-Wasserzeichen und andere Formen."""
    for s in _x(pict, ".//v:shape"):
        if not (s.get("id") or "").startswith("PowerPlusWaterMarkObject"):
            continue
        tp = _x(s, "v:textpath")
        if not tp or tp[0].get("string") is None:
            return None
        stil = {}
        for teil in (s.get("style") or "").split(";"):
            if ":" in teil:
                k, v = teil.split(":", 1)
                stil[k.strip().lower()] = v.strip()
        farbe = (s.get("fillcolor") or "silver").strip().lower()
        farbe = _VML_FARBEN.get(farbe, farbe if farbe.startswith("#") and len(farbe) == 7 else "#c0c0c0")
        try:
            winkel = float(stil.get("rotation", "0"))
        except ValueError:
            winkel = 0.0
        winkel = winkel - 360 if winkel > 180 else winkel
        w = {"text": tp[0].get("string"), "farbe": farbe, "winkel": winkel}
        schrift = (tp[0].get("style") or "").replace("&quot;", '"')
        for teil in schrift.split(";"):
            if teil.strip().lower().startswith("font-family:"):
                w["schrift"] = teil.split(":", 1)[1].strip().strip('"')
        fill = _x(s, "v:fill")
        if fill and fill[0].get("opacity"):
            roh = fill[0].get("opacity")
            try:
                deck = float(roh[:-1]) / 65536 if roh.endswith("f") else float(roh)
                w["transparenz"] = int(round((1 - max(0.0, min(1.0, deck))) * 100))
            except ValueError:
                pass
        return w
    return None


_SHAPETYPE = ('<v:shapetype xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office" id="_x0000_t136" coordsize="21600,21600" o:spt="136" adj="10800" '
              'path="m@7,l@8,m@5,21600l@6,21600e"><v:formulas><v:f eqn="sum #0 0 10800"/><v:f eqn="prod #0 2 1"/><v:f eqn="sum 21600 0 @1"/><v:f eqn="sum 0 0 @2"/>'
              '<v:f eqn="sum 21600 0 @3"/><v:f eqn="if @0 @3 0"/><v:f eqn="if @0 21600 @1"/><v:f eqn="if @0 0 @2"/><v:f eqn="if @0 @4 21600"/><v:f eqn="mid @5 @6"/>'
              '<v:f eqn="mid @8 @5"/><v:f eqn="mid @7 @8"/><v:f eqn="mid @6 @7"/><v:f eqn="sum @6 0 @5"/></v:formulas><v:path textpathok="t" o:connecttype="custom" '
              'o:connectlocs="@9,0;@10,10800;@11,21600;@12,10800" o:connectangles="270,180,90,0"/><v:textpath on="t" fitshape="t"/><v:handles><v:h position="#0,bottomRight" '
              'xrange="6629,14971"/></v:handles><o:lock v:ext="edit" text="t" shapetype="t"/></v:shapetype>')


def wasserzeichen_zu_xml(w: dict, nummer: int):
    """``PageSettings.watermark`` (Text) → ``w:r`` mit ``w:pict`` für die Kopfzeile; ``None`` ohne Text."""
    from xml.sax.saxutils import quoteattr
    text = (w.get("text") or "").strip()
    if not text:
        return None
    winkel = float(w.get("winkel", -45) or 0)
    drehung = winkel + 360 if winkel < 0 else winkel
    breite = max(120.0, min(560.0, len(text) * 52.0))
    hoehe = breite / max(1, len(text)) * 1.9
    farbe = (w.get("farbe") or "#c0c0c0")
    deck = 1 - max(0, min(100, int(w.get("transparenz", 50) or 0))) / 100
    schrift = str(w.get("schrift") or "Calibri").replace('"', "")
    xml = (f'<w:r xmlns:w="{W_NS}" xmlns:v="{NS["v"]}" xmlns:o="{NS["o"]}"><w:rPr><w:noProof/></w:rPr><w:pict>{_SHAPETYPE}'
           f'<v:shape id="PowerPlusWaterMarkObject{nummer}" o:spid="_x0000_s{2048 + nummer}" type="#_x0000_t136" style="position:absolute;margin-left:0;margin-top:0;'
           f'width:{breite:.0f}pt;height:{hoehe:.0f}pt;rotation:{drehung:g};z-index:-251658752;mso-position-horizontal:center;mso-position-horizontal-relative:margin;'
           f'mso-position-vertical:center;mso-position-vertical-relative:margin" o:allowincell="f" fillcolor={quoteattr(farbe)} stroked="f">'
           f'<v:fill opacity="{deck:.2f}"/><v:textpath style="font-family:&quot;{schrift}&quot;;font-size:1pt" string={quoteattr(text)}/></v:shape></w:pict></w:r>')
    from docx.oxml import parse_xml
    return parse_xml(xml)
