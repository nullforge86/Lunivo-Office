"""DOCX: Formen und Textfelder aus dem XML ins Dokumentmodell lesen (ohne Qt). Schreiben: ``docx_formen_schreiben``; Gruppen: ``docx_gruppen``;
Rahmen: ``docx_rahmen``; Wasserzeichen: ``docx_wasserzeichen``; Namensräume und Geometrien: ``docx_namensraeume``.

Der native Leser und Schreiber (``docx_dokument_leser``, ``docx_modell_schreiber``) benutzen die Umwandlungen hier. Die Daten haben die Form, die der Renderer
(``core/layout/drucklayout/ausgabe/seite/objektrenderer.py``) schon liest:

* Form und Textfeld: ``FreiesObjekt``/``InlineObjekt`` mit ``daten`` = Angabe wie bei frei positionierten Bildern (``dreh``, ``flipH``, ``fuell``, ``rand``, ``alt`` …) und
  darin ``daten["daten"]`` mit den Parametern der Form (``form``, ``fuell``, ``linie``, ``strich``, ``text``) bzw. des Textfelds (``text``, ``schrift``, ``pt``, ``farbe``, ``innen``).
* Das Zeichnungselement der Datei bleibt zusätzlich als ``daten["docx_roh"]`` erhalten; der Schreiber setzt es mit Größe und Lage aus dem Modell wieder ein, so gehen
  Eigenschaften, die das Modell nicht kennt (Verläufe, Effekte, Textrichtung …), nicht verloren.
* Seitenrahmen: ``PageSettings.border``; Wasserzeichen: ``PageSettings.watermark``; Absatzrahmen: Absatzformat ``rahmen`` („Farbe|Breite pt|Art|Seiten|Abstände“)."""
from __future__ import annotations


from filter.docx.docx_erhalt import Beziehung, W, als_text, hat_beziehung
from filter.docx.docx_fuellung import custgeom_lesen, fuellung_lesen, linie_lesen, pfeil_lesen, schatten_lesen
from filter.docx.docx_effekte import aus_rpr
from filter.docx.docx_namensraeume import _WP, _A, _WPS, EMU_JE_PX, FORM_URI, GEOMETRIE


# --------------------------------------------------------------------------------------------------------------------------------------------------------------
# Formen und Textfelder (wps:wsp in w:drawing)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------
def ist_form(drawing) -> bool:
    """Wahr, wenn die Zeichnung eine Form ist."""
    gd = drawing.find(f".//{_A}graphicData")
    return gd is not None and gd.get("uri", "") == FORM_URI


def _farbe_von(fill) -> str:
    """Farbe einer ``a:solidFill`` als „#rrggbb“; leer, wenn es keine einfache RGB-Farbe ist."""
    if fill is None:
        return ""
    c = fill.find(_A + "srgbClr")
    return "#" + c.get("val").lower() if c is not None and c.get("val") else ""


def _absaetze_reich(txbx, fmt: dict, stile=None) -> list:
    """Die Absätze eines Textfelds mit ihrem Format: ``[{"laeufe": [(Text, {schrift, pt, fett, kursiv, farbe})], "ausr", "links", "rechts", "erste", "vor", "nach", "zeile": (Art, Wert)}]``
    (Bildpunkte). Wirksam sind die Standardwerte der Datei, die Absatzvorlage (``stile``: Objekt mit ``kette``, ``rpr0``, ``ppr0``, ``standard``) und die direkten Angaben;
    was nirgends steht, nimmt ein Lauf vom ersten Lauf des Textfelds (``fmt``); Fett und Kursiv nur aus der Datei."""
    def an(e):
        """Wahr, wenn die Eigenschaft eingeschaltet ist."""
        return e is not None and e.get(W + "val") not in ("0", "false", "off")

    def lauf_angaben(f: dict, rpr) -> None:
        """Zeichenangaben des Laufs übernehmen."""
        if rpr is None:
            return
        fonts = rpr.find(W + "rFonts")
        if fonts is not None and (fonts.get(W + "ascii") or fonts.get(W + "hAnsi")):
            f["schrift"] = fonts.get(W + "ascii") or fonts.get(W + "hAnsi")
        sz = rpr.find(W + "sz")
        if sz is not None and (sz.get(W + "val") or "").isdigit():
            f["pt"] = int(sz.get(W + "val")) / 2
        farbe = rpr.find(W + "color")
        if farbe is not None and (farbe.get(W + "val") or "") not in ("", "auto"):
            f["farbe"] = "#" + farbe.get(W + "val").lower()
        for k, n in (("fett", "b"), ("kursiv", "i")):
            e = rpr.find(W + n)
            if e is not None:
                f[k] = an(e)
        abst = rpr.find(W + "spacing")
        if abst is not None:                                                  # Zeichenabstand: Twips → Bildpunkte nach jedem Zeichen
            try:
                f["abstand"] = float(abst.get(W + "val") or 0) / 15.0
            except ValueError:
                pass

    def zahl(w: dict, name):
        """Zahl in Punkt aus dem Wert; 0 ohne Wert."""
        try:
            return float(w[name]) / 15.0 if w.get(name) not in (None, "") else 0.0
        except ValueError:
            return 0.0

    aus = []
    for p in txbx.iter(W + "p"):
        ppr = p.find(W + "pPr")
        ps = ppr.find(W + "pStyle") if ppr is not None else None
        stil_id = ps.get(W + "val") if ps is not None else (stile.standard if stile is not None else None)
        kette = stile.kette(stil_id) if stile is not None else []
        basis = {k: v for k, v in fmt.items() if k in ("schrift", "pt", "farbe")}
        if stile is not None:
            lauf_angaben(basis, stile.rpr0)
            for e in kette:
                lauf_angaben(basis, e.find(W + "rPr"))
        laeufe = []
        for r in p.iter(W + "r"):
            text = "".join(t.text or "" for t in r.iter(W + "t"))
            if not text:
                continue
            f = dict(basis)
            lauf_angaben(f, r.find(W + "rPr"))
            laeufe.append((text, {k: v for k, v in f.items() if v not in (False, None)}))
        w = {"jc": None}
        quellen = ([stile.ppr0] if stile is not None else []) + [e.find(W + "pPr") for e in kette] + [ppr]
        for q in quellen:
            if q is None:
                continue
            jc = q.find(W + "jc")
            if jc is not None:
                w["jc"] = jc.get(W + "val")
            for n in ("ind", "spacing"):
                e = q.find(W + n)
                if e is not None:
                    for k, v in e.attrib.items():
                        w[n + ":" + k.split("}")[-1]] = v
        a = {"laeufe": laeufe, "ausr": {"center": "mitte", "right": "rechts", "both": "block", "end": "rechts"}.get(w["jc"] or "", "links")}
        ind = {k[4:]: v for k, v in w.items() if k.startswith("ind:")}
        sp = {k[8:]: v for k, v in w.items() if k.startswith("spacing:")}
        a["links"] = zahl(ind, "left") or zahl(ind, "start")
        a["rechts"] = zahl(ind, "right") or zahl(ind, "end")
        a["erste"] = zahl(ind, "firstLine") - zahl(ind, "hanging")
        a["vor"], a["nach"] = zahl(sp, "before"), zahl(sp, "after")
        if (sp.get("line") or "").isdigit():
            z = int(sp["line"])
            regel = sp.get("lineRule") or "auto"
            a["zeile"] = ("proportional", z / 240.0 * 100.0) if regel == "auto" else (("fixed" if regel == "exact" else "min"), z / 15.0)
        aus.append(a)
    return aus


def _absaetze_text(txbx) -> tuple[str, dict]:
    """Text eines Textfelds (``w:txbxContent``) mit Schrift, Größe, Farbe und Fettdruck des ersten Laufs."""
    zeilen, fmt = [], {}
    for p in txbx.iter(W + "p"):
        text = ""
        for r in p.iter(W + "r"):
            text += "".join(t.text or "" for t in r.iter(W + "t"))
            rpr = r.find(W + "rPr")
            if rpr is not None and not fmt:
                fonts = rpr.find(W + "rFonts")
                if fonts is not None and (fonts.get(W + "ascii") or fonts.get(W + "hAnsi")):
                    fmt["schrift"] = fonts.get(W + "ascii") or fonts.get(W + "hAnsi")
                sz = rpr.find(W + "sz")
                if sz is not None and (sz.get(W + "val") or "").isdigit():
                    fmt["pt"] = int(sz.get(W + "val")) / 2
                farbe = rpr.find(W + "color")
                if farbe is not None and (farbe.get(W + "val") or "") not in ("", "auto"):
                    fmt["farbe"] = "#" + farbe.get(W + "val").lower()
                for k, n in (("fett", "b"), ("kursiv", "i")):
                    e = rpr.find(W + n)
                    if e is not None and e.get(W + "val") not in ("0", "false", "off"):
                        fmt[k] = True
        zeilen.append(text)
    return "\n".join(zeilen), fmt


def _fremde_beziehung(drawing, blip_erlaubt: bool) -> bool:
    """Verweist die Zeichnung auf andere Dateiteile? Bildfüllungen (``a:blip``) zählen nicht, wenn ``blip_erlaubt``."""
    r = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    for e in drawing.iter():
        for k in e.attrib:
            if k.startswith(r) and not (blip_erlaubt and e.tag == _A + "blip" and k == r + "embed"):
                return True
    return False


def form_aus_zeichnung(drawing, huelle, thema: dict | None = None, bild_holen=None, stile=None) -> dict:
    """Form oder Textfeld (``w:drawing`` mit ``wps:wsp``) → {"art", "breite", "hoehe", "alt", "daten"}; ``Beziehung`` bei Verweisen auf andere Teile (Bildfüllung …),
    ``ValueError`` bei Gruppen, verknüpften Textfeldern und anderem, das sich nicht abbilden lässt."""
    gd = drawing.find(f".//{_A}graphicData")
    wsp = gd.find(_WPS + "wsp") if gd is not None else None
    if wsp is None:
        raise ValueError("Gruppe oder anderes Zeichnungsobjekt")
    if _fremde_beziehung(drawing, bild_holen is not None):
        raise Beziehung("Zeichnung")
    if wsp.find(_WPS + "linkedTxbx") is not None:
        raise ValueError("verknüpftes Textfeld")
    ext = huelle.find(_WP + "extent")
    breite, hoehe = float(ext.get("cx")) / EMU_JE_PX, float(ext.get("cy")) / EMU_JE_PX
    docpr = huelle.find(_WP + "docPr")
    alt = (docpr.get("descr") or "") if docpr is not None else ""
    sp = wsp.find(_WPS + "spPr")
    txbx = wsp.find(_WPS + "txbx")
    cnv = wsp.find(_WPS + "cNvSpPr")
    textfeld = cnv is not None and cnv.get("txBox") in ("1", "true")
    angabe: dict = {}
    fuell, linie, strich, linienart, fuell_dict = "", "", 0.0, "einfach", None
    schatten, freiform, pfeil = None, None, ""
    prst = "rect"
    if sp is not None:
        xf = sp.find(_A + "xfrm")
        if xf is not None:
            if xf.get("rot"):
                grad = int(xf.get("rot")) / 60000.0
                angabe["dreh"] = grad - 360 if grad > 180 else grad
            if xf.get("flipH") in ("1", "true"):
                angabe["flipH"] = True
            if xf.get("flipV") in ("1", "true"):
                angabe["flipV"] = True
        geo = sp.find(_A + "prstGeom")
        prst = geo.get("prst") if geo is not None else "custom"
        voll = fuellung_lesen(sp, thema, bild_holen)
        if voll:
            fuell, fuell_dict = voll.get("farbe") or "", voll
        rand_ln = linie_lesen(sp, thema)
        if rand_ln:
            linie, strich, linienart = rand_ln["farbe"], rand_ln["b"], rand_ln["art"]
        schatten, freiform, pfeil = schatten_lesen(sp, thema), custgeom_lesen(sp), pfeil_lesen(sp)
    text, fmt = _absaetze_text(txbx) if txbx is not None else ("", {})
    if fuell_dict:
        angabe["fuell"] = fuell_dict
    if linie:
        angabe["rand"] = {"farbe": linie, "b": strich or 1.0, "art": linienart}
    if alt:
        angabe["alt"] = alt
    if schatten:
        angabe["schatten"] = schatten
    bp0 = wsp.find(_WPS + "bodyPr")
    warp = bp0.find(_A + "prstTxWarp") if bp0 is not None else None
    wordart = warp is not None and warp.get("prst") not in (None, "textNoShape") and text.strip() != ""
    if wordart:                                                              # WordArt: der Text mit seinen Effekten (Füllung, Kontur, Schatten) als Pfad, keine Form mit Text
        art = "wordart"
        rpr = txbx.find(f".//{W}r/{W}rPr") if txbx is not None else None
        eff = (aus_rpr(rpr) if rpr is not None else None) or {}
        farbe = eff.get("farbe") or fmt.get("farbe") or "#000000"
        innen = {"text": text, "schrift": fmt.get("schrift", "Liberation Sans"), "pt": fmt.get("pt", 36), "fett": bool(fmt.get("fett", True)), "kursiv": bool(fmt.get("kursiv")),
                 "fuell": {"art": "farbe", "farbe": farbe}, "warp": warp.get("prst")}
        if eff.get("kontur"):
            innen["kontur"] = {"farbe": eff.get("kontur_farbe") or "#000000", "b": float(eff.get("kontur_breite") or 0.75) * 96 / 72}
        if eff.get("schatten"):
            innen["schatten"] = (eff["schatten"].get("farbe") if isinstance(eff["schatten"], dict) else None) or "#808080"
    elif textfeld or (txbx is not None and prst == "rect" and not fuell and not linie):
        art = "textfeld"
        innen = {"text": text, "schrift": fmt.get("schrift", "Liberation Sans"), "pt": fmt.get("pt", 11), "farbe": fmt.get("farbe", "#1f1f1f")}
        for k in ("fett", "kursiv"):
            if fmt.get(k):
                innen[k] = True
        innen["absaetze"] = _absaetze_reich(txbx, fmt, stile)
        bp = wsp.find(_WPS + "bodyPr")
        if bp is not None:
            standard = {"lIns": 91440, "tIns": 45720, "rIns": 91440, "bIns": 45720}
            try:
                innen["innen"] = [round(float(bp.get(k) or standard[k]) / EMU_JE_PX, 2) for k in ("lIns", "tIns", "rIns", "bIns")]
            except ValueError:
                pass
    else:
        art = "form"
        innen = {"form": GEOMETRIE.get(prst, "rechteck"), "fuell": fuell, "linie": linie or "", "strich": strich if linie else 0.0, "text": text}
        if text:
            innen.update({"schrift": fmt.get("schrift", "Liberation Sans"), "pt": fmt.get("pt", 11), "farbe": fmt.get("farbe", "")})
            for k in ("fett", "kursiv"):
                if fmt.get(k):
                    innen[k] = True
        if freiform:                                                         # freie Geometrie: normalisierter Pfad, wird mit der Form skaliert
            innen["form"], innen["pfad_norm"] = "freiform", freiform["ops"]
            if freiform["offen"]:
                innen["offen"] = True
        elif prst not in GEOMETRIE:
            innen["docx_geometrie"] = prst
        if pfeil:
            innen["pfeil"] = pfeil
    angabe["daten"] = innen
    if not hat_beziehung(drawing):                                # mit Bildfüllung (Verweis auf einen Dateiteil) entsteht die Zeichnung beim Speichern neu aus dem Modell
        angabe["docx_roh"] = als_text(drawing)
    return {"art": art, "breite": breite, "hoehe": hoehe, "alt": alt, "daten": angabe}


_V = "{urn:schemas-microsoft-com:vml}"
_VML_EINHEIT_PX = {"pt": 96 / 72, "in": 96.0, "cm": 96 / 2.54, "mm": 96 / 25.4, "px": 1.0}


def _vml_stil(el) -> dict:
    """Das Attribut ``style`` eines VML-Elements als Verzeichnis."""
    aus = {}
    for teil in (el.get("style") or "").split(";"):
        if ":" in teil:
            k, v = teil.split(":", 1)
            aus[k.strip().lower()] = v.strip()
    return aus


def _vml_px(wert) -> float | None:
    """Maß wie ``380pt`` oder ``2in`` in Bildpunkten (96 dpi); ``None`` ohne gültige Angabe."""
    t = (wert or "").strip().lower()
    for einheit, faktor in _VML_EINHEIT_PX.items():
        if t.endswith(einheit):
            try:
                return float(t[:-len(einheit)]) * faktor
            except ValueError:
                return None
    try:
        return float(t) if t else None
    except ValueError:
        return None


def textfeld_aus_vml(pict, stile=None) -> dict | None:
    """Textfeld in VML (``w:pict`` mit ``v:rect``/``v:shape`` und ``v:textbox``), das in der Zeile steht → wie ``form_aus_zeichnung``
    {"art", "breite", "hoehe", "alt", "daten"}; ``None``, wenn es nicht abbildbar ist (mehrere Objekte, kein Textfeld, frei positioniert)."""
    formen = [e for e in pict if e.tag in (_V + "rect", _V + "shape", _V + "roundrect")]
    if len(formen) != 1:
        return None
    form = formen[0]
    box = form.find(_V + "textbox")
    inhalt = box.find(W + "txbxContent") if box is not None else None
    if inhalt is None:
        return None
    stil = _vml_stil(form)
    if (stil.get("position") or "static") != "static" or "margin-left" in stil or "margin-top" in stil or "mso-position-horizontal" in stil:
        return None                                                          # frei auf dem Blatt: bleibt dem Rückfall überlassen
    breite, hoehe = _vml_px(stil.get("width")), _vml_px(stil.get("height"))
    if not breite or not hoehe:
        return None
    text, fmt = _absaetze_text(inhalt)
    angabe: dict = {}
    fuell = (form.get("fillcolor") or "").lower()
    if form.get("filled") != "f" and len(fuell) == 7 and fuell.startswith("#"):
        angabe["fuell"] = {"art": "farbe", "farbe": fuell}
    if form.get("stroked") != "f":
        linie = (form.get("strokecolor") or "").lower()
        angabe["rand"] = {"farbe": linie if len(linie) == 7 and linie.startswith("#") else "#000000", "b": 1.0, "art": "einfach"}
    innen = {"text": text, "schrift": fmt.get("schrift", "Liberation Sans"), "pt": fmt.get("pt", 11), "farbe": fmt.get("farbe", "#1f1f1f")}
    for k in ("fett", "kursiv"):
        if fmt.get(k):
            innen[k] = True
    innen["absaetze"] = _absaetze_reich(inhalt, fmt, stile)
    angabe["daten"] = innen
    angabe["docx_roh"] = als_text(pict)
    return {"art": "textfeld", "breite": breite, "hoehe": hoehe, "alt": "", "daten": angabe, "_vorlage_absatz": inhalt.find(W + "p")}
