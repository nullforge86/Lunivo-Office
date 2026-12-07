"""Diagrammteile am gewählten Diagramm (freies Objekt): Auswahl, Treffer beim Mausklick und Formate je Teil. Keine Oberfläche.

Die Auswahl steht in ``a["daten"]["teil"]`` (Schlüssel aus ``diagramm.teile``), die Formate in ``a["daten"]["teil_format"][teil]``:
``{"fuell": "#rrggbb", "linie": {"farbe", "breite", "art"}, "schatten": {"farbe", "abstand"}, "leuchten": {"farbe", "radius"},
"text": {"farbe", "groesse", "fett"}}`` — jeder Schlüssel darf fehlen. Die Mausbedienung (``freie_bilder_bedienung.py``) ruft ``teil_bei`` und
``teil_waehlen`` auf."""
from __future__ import annotations

import json

from PySide6.QtCore import QPointF, QRectF

from vcl.oberflaeche.rendering.diagramme import fx_normal, teil_geo, teile
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import daten_lesen, daten_still, ziel, aendern_aus_frei_objekt

# Angaben, die ``diagramm_teil_format_setzen`` kennt (Aufbau: ``diagramm_format``); die Wörterbücher in ``_ZUSAMMEN`` werden mit den vorhandenen
# Angaben zusammengeführt (Angaben mit dem Wert None fallen dabei heraus). Die Effekte des Diagrammbereichs gehören dem Objekt (``a["fx"]``):
# Schatten und Leuchten außerhalb des Bildes gibt es nur dort.
FORMAT_SCHLUESSEL = ("fuell", "linie", "schatten", "leuchten", "reflektion", "weich", "d3", "drehung", "text", "achse", "reihe")
_ZUSAMMEN = ("linie", "text", "achse", "reihe")
EFFEKTE = ("schatten", "leuchten", "reflektion", "weich", "d3", "drehung")


def teil_gewaehlt(ed) -> str | None:
    """Schlüssel des gewählten Diagrammteils des gewählten Diagramms oder None (auch wenn der Teil inzwischen fehlt)."""
    d = daten_lesen(ed, "diagramm")
    t = d.get("teil") if d else None
    return t if t and t in {k for k, _n in teile(d)} else None


def teil_name(ed) -> str:
    """Anzeigename des gewählten Teils (Feld „Diagrammbereich“ in den Diagrammtools); leer, wenn keiner gewählt ist."""
    d = daten_lesen(ed, "diagramm")
    t = teil_gewaehlt(ed)
    return dict(teile(d)).get(t, "") if d and t else ""


def teil_waehlen(ed, schluessel: str | None) -> bool:
    """Einen Teil wählen (None: Auswahl aufheben). Das Bild wird nicht neu gezeichnet."""
    d = daten_lesen(ed, "diagramm")
    if d is None:
        return False
    if schluessel and schluessel not in {k for k, _n in teile(d)}:
        return False
    return daten_still(ed, "diagramm", teil=schluessel or None)


def geo_gemerkt(ed, d: dict, b: float, h: float) -> dict:
    """Geometrie der Teile, zwischengemerkt, bis sich Daten oder Größe ändern."""
    schl = (json.dumps({k: v for k, v in d.items() if k != "teil"}, sort_keys=True, default=str), round(b), round(h))
    c = getattr(ed, "_dg_teile_cache", None)
    if c is None or c[0] != schl:
        c = (schl, teil_geo(d, b, h))
        ed._dg_teile_cache = c
    return c[1]


def teil_bei(ed, pos) -> str | None:
    """Der Diagrammteil unter ``pos`` (QPointF im Editor, dieselben Koordinaten wie die Rechtecke von ``ed._frei_liste()``) für das gewählte
    Diagramm; Drehung und Zoom sind berücksichtigt. Innerhalb des Diagramms ohne anderen Treffer: ``diagrammbereich``; außerhalb: None."""
    z = ziel(ed)
    if z is None or z[0] != "diagramm":
        return None
    _art, d, _oid, a, _bild = z
    r = next((x[3] for x in ed._frei_liste() if x[0] == ed._frei_sel), None)      # Schlüssel der Liste: wie die Auswahl des Editors
    if r is None or r.width() <= 0 or r.height() <= 0:
        return None
    b, h = float(a["b"]), float(a["h"])
    lp = _diagramm_punkt(pos, r, float(a.get("dreh", 0.0) or 0.0), b, h)
    if not QRectF(0, 0, b, h).contains(lp):
        return None
    geo = geo_gemerkt(ed, d, b, h)
    treffer = _treffer(geo, {k for k, _n in teile(d)}, lp)
    return min(treffer)[1] if treffer else "diagrammbereich"


def _diagramm_punkt(pos, r: QRectF, dreh: float, b: float, h: float) -> QPointF:
    """``pos`` im Editor als Punkt im Diagramm (Breite ``b`` × Höhe ``h``); die Drehung um die Mitte von ``r`` wird zurückgenommen."""
    from PySide6.QtGui import QTransform
    p = QPointF(pos)
    if dreh:
        p = QTransform().translate(r.center().x(), r.center().y()).rotate(-dreh).translate(-r.center().x(), -r.center().y()).map(p)
    return QPointF((p.x() - r.x()) * b / r.width(), (p.y() - r.y()) * h / r.height())


def _treffer(geo: dict, erlaubt: set, lp: QPointF) -> list:
    """(Rang, Teil) aller Teile, die ``lp`` enthalten; kleinster Rang gewinnt (Balken vor Gitterstreifen vor Flächen nach Größe)."""
    treffer = []
    for k in erlaubt:
        rr = geo.get(k)
        if not isinstance(rr, QRectF):
            continue
        if k.startswith("reihe_") and geo.get("balken_" + k[6:]):                      # Säulen/Balken: nur die einzelnen Balken zählen
            if any(x.contains(lp) for x in geo["balken_" + k[6:]]):
                treffer.append((0.0, k))
        elif k == "gitter_haupt":                                                        # nur die Streifen um die Linien
            if any(x.contains(lp) for x in geo.get("gitter_linien") or []):
                treffer.append((1.0, k))
        elif rr.contains(lp):
            treffer.append((rr.width() * rr.height(), k))
    return treffer


# ---- Formate je Teil -------------------------------------------------------------------------------------------------------------
def diagramm_teil_format_lesen(ed, teil: str | None = None) -> dict:
    """Das Format des gewählten Teils (oder von ``teil``) als Kopie; leer, wenn nichts gesetzt ist oder kein Diagramm gewählt ist. Beim Diagrammbereich
    kommen die Effekte des Objekts (``a["fx"]``) dazu."""
    z = ziel(ed)
    d = daten_lesen(ed, "diagramm")
    if d is None:
        return {}
    t = teil or teil_gewaehlt(ed) or "diagrammbereich"
    fmt = json.loads(json.dumps((d.get("teil_format") or {}).get(t) or {}))
    if t == "diagrammbereich" and z is not None:
        fmt.update({k: v for k, v in json.loads(json.dumps(z[3].get("fx") or {})).items() if k in EFFEKTE})
    return fmt


def _ohne_leer(w: dict) -> dict:
    """Einträge ohne leere Werte."""
    return {k: v for k, v in w.items() if v is not None}


def _objekt_effekt_setzen(obj_fx: dict, k: str, v) -> None:
    """Effekt am Objekt setzen oder entfernen."""
    if v is None or v is False:
        obj_fx.pop(k, None)
    else:
        obj_fx[k] = dict(v) if isinstance(v, dict) else dict(fx_normal({k: True})[k])


def _format_wert_setzen(fmt: dict, k: str, v) -> None:
    """Einen Wert ins Teilformat: None/False entfernt, Wörterbücher der ``_ZUSAMMEN`` werden mit den vorhandenen zusammengeführt (leer = entfernt)."""
    if v is None or v is False:
        fmt.pop(k, None)
    elif k in _ZUSAMMEN and isinstance(v, dict):
        neu = _ohne_leer({**(fmt.get(k) or {}), **v})
        if neu:
            fmt[k] = neu
        else:
            fmt.pop(k, None)
    else:
        fmt[k] = v


def _objekt_effekte_lesen(ed) -> dict:
    """Effekte des gewählten Objekts."""
    z = ziel(ed)
    return dict(z[3].get("fx") or {}) if z else {}


def _werte_setzen(fmt: dict, obj_fx: dict | None, kw: dict) -> bool:
    """Werte ins Teilformat bzw. (Effekte des Diagrammbereichs) ins Objekt; True, wenn Objekteffekte berührt wurden."""
    geaendert_fx = False
    for k, v in kw.items():
        if obj_fx is not None and k in EFFEKTE:
            geaendert_fx = True
            _objekt_effekt_setzen(obj_fx, k, v)
        else:
            _format_wert_setzen(fmt, k, v)
    return geaendert_fx


def _text_drehung(ed, kw: dict) -> dict:
    """„Text nicht drehen“: die Drehung des Objekts merkt sich das Diagramm für das Zeichnen."""
    if "text" in kw and isinstance(kw["text"], dict) and (kw["text"].get("feld") or {}).get("gerade"):
        z = ziel(ed)
        return {"objekt_dreh": float(z[3].get("dreh", 0.0) or 0.0) if z else 0.0}
    return {}


def diagramm_teil_format_setzen(ed, teil: str | None = None, **kw) -> bool:
    """Format des gewählten Teils (``teil`` nennt einen anderen) ändern und das Diagramm neu zeichnen. ``fuell`` (Farbe, Wörterbuch, ``""`` = keine
    Füllung, None entfernt = Automatisch), ``linie``/``text``/``achse``/``reihe`` (Wörterbuch, wird mit den vorhandenen Angaben zusammengeführt; None
    entfernt alles), ``schatten``/``reflektion``/``leuchten``/``weich``/``d3``/``drehung`` (Wörterbuch, True für die Vorgabe, None/False entfernt).
    Ohne Teil: ``diagrammbereich``; dessen Effekte werden am Objekt gespeichert."""
    d = daten_lesen(ed, "diagramm")
    if d is None or set(kw) - set(FORMAT_SCHLUESSEL):
        return False
    t = teil or teil_gewaehlt(ed) or "diagrammbereich"
    alle = {k: dict(v) for k, v in (d.get("teil_format") or {}).items()}
    fmt = alle.get(t, {})
    obj_fx = _objekt_effekte_lesen(ed) if t == "diagrammbereich" else None      # Effekte außerhalb des Bildes: am Objekt
    geaendert_fx = _werte_setzen(fmt, obj_fx, kw)
    if fmt:
        alle[t] = fmt
    else:
        alle.pop(t, None)
    ok = aendern_aus_frei_objekt(ed, "diagramm", teil_format=alle or None, **_text_drehung(ed, kw))
    if ok and geaendert_fx:
        ok = aendern_aus_frei_objekt(ed, "diagramm", form_effekt=obj_fx or None)
    return ok
