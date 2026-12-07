"""Bedienfunktionen für Formen."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten
from PySide6.QtCore import QRectF
from PySide6.QtGui import QColor, QImage, QPainter
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BE
from writer.anbindung import fo_schluessel
from writer.anbindung import vorlagen_aus_formen_daten as vorlagen
from writer.anbindung import form_daten
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import daten_lesen, aendern_aus_frei_objekt, einfuegen_aus_frei_objekt, ziel, art_gewaehlt
import vcl.oberflaeche.rendering.formen.katalog as A
import vcl.oberflaeche.rendering.formen.katalog as K
from vcl.oberflaeche.rendering.formen.einfuegen import _zeichnen, _gruppe_zeichnen


def form_aendern(ed, **felder) -> bool:
    """Parameter der markierten Form ändern (fuell, linie, strich, text, form, breite, hoehe) und neu zeichnen. Eine als freies Objekt
    gewählte Form (``vcl/oberflaeche/widgets/objektwerkzeuge/freiobjekte/frei_objekt.py``) geht vor; sonst gilt das Bild im Text (ältere Dokumente)."""
    if art_gewaehlt(ed) == "form":
        schluessel = fo_schluessel()
        kw = {schluessel[k]: v for k, v in felder.items() if v is not None and k in schluessel}
        return aendern_aus_frei_objekt(ed, "form", **kw) if kw else True
    i = ed.inline_gewaehlt()
    if i is None or i.art != "form":
        return False
    d = form_daten({"daten": i.daten.get("daten") or {}}, i.breite, i.hoehe)
    d.update({k: v for k, v in felder.items() if v is not None})
    if "form" not in d:
        return False
    return ed.inline_neu_zeichnen(_zeichnen(d), d, d["breite"], d["hoehe"])


def vorlage(ed, name: str) -> bool:
    """Formvorlage auf die gewählte Form anwenden."""
    for n, fu, li, st in vorlagen():
        if n == name:
            return form_aendern(ed, fuell=fu, linie=li, strich=st)
    return False


def gruppieren(ed) -> str:
    """→ '' bei Erfolg, sonst die Begründung."""
    objekte = ed.inline_objekte_der_auswahl()
    if not objekte:
        return "Markieren Sie mindestens zwei Formen (und nichts außer Formen) nebeneinander."
    kinder = []
    for o in objekte:
        if o.art != "form":
            return "Nur einfache Formen lassen sich gruppieren."
        kinder.append(form_daten({"daten": o.daten.get("daten") or {}}, o.breite, o.hoehe))
    if len(kinder) < 2:
        return "Eine Gruppe braucht mindestens zwei Formen."
    img = _gruppe_zeichnen(kinder)
    alt = "Gruppe aus " + ", ".join(k["form"] for k in kinder)
    with _bearbeiten.schritt(ed.kennung, "Gruppieren"):
        _bearbeiten.aenderung_loeschen(ed.kennung)
        BE.qimage_einfuegen(ed, img, alt, "gruppe", {"kinder": kinder})
    return ""


def gruppe_aufheben(ed) -> str:
    """Gewählte Gruppe auflösen."""
    g = ed.inline_gewaehlt()
    if g is None:
        return "Keine Gruppe ausgewählt."
    if g.art != "gruppe":
        return "Das ausgewählte Objekt ist keine Gruppe."
    kinder = (g.daten.get("daten") or {}).get("kinder", [])
    with _bearbeiten.schritt(ed.kennung, "Gruppierung aufheben"):
        _bearbeiten.aenderung_loeschen(ed.kennung)
        for k in kinder:
            BE.qimage_einfuegen(ed, _zeichnen(k), "Form: " + k["form"], "form", k)
    return ""


# ---- Anpassungsgriff (die gelbe Raute) und Formwechsel ----------------------------------------------------------------------------
def anpass_griffe(form: str, rect, adj=None) -> list:
    """Lage aller Anpassungsgriffe der Form im Rechteck ``rect`` (QRectF, beliebiges Koordinatensystem; Ergebnis im selben) — leer, wenn die Form
    keine hat. ``adj`` = Parameterliste aus ``daten["adj"]`` (fehlt sie: Standardwerte)."""
    return A.griffe(form, rect, adj)


def anpass_griff(form: str, rect, adj=None, index: int = 0):
    """Lage des Griffs ``index`` (QPointF) oder None, wenn die Form keinen hat."""
    g = anpass_griffe(form, rect, adj)
    return g[index] if 0 <= index < len(g) else None


def anpassen(form: str, wert: float, adj=None, index: int = 0) -> list[float]:
    """Neue Parameterliste für ``daten["adj"]``: Parameter ``index`` = ``wert`` (begrenzt), die übrigen bleiben; leer bei einer Form ohne Griff."""
    return A.setzen(form, wert, adj, index)


def anpass_setzen(ed, wert: float, index: int = 0) -> bool:
    """Parameter ``index`` der gewählten freien Form setzen und neu zeichnen."""
    d = daten_lesen(ed, "form")
    if d is None or not anpass_griffe(d.get("form", "Rechteck"), QRectF(0, 0, 1, 1)):
        return False
    return aendern_aus_frei_objekt(ed, "form", adj=anpassen(d["form"], wert, d.get("adj"), index))


def form_wechseln(ed, name: str) -> bool:
    """Die gewählte freie Form durch ``name`` ersetzen; Größe, Füllung und Kontur bleiben, die Anpassung (``adj``) fällt weg."""
    if daten_lesen(ed, "form") is None or not (K.form_vorhanden(name) or name in ("Rechteck", "Textfeld")):
        return False
    return aendern_aus_frei_objekt(ed, "form", form=name, adj=None, punkte=None)


def frei_daten(ed) -> dict | None:
    """Die Parameter der gewählten Form als freies Objekt (Kopie) oder None."""
    return daten_lesen(ed, "form")


# ---- Zeichenbereich (Einfügen ▸ Formen ▸ Neuer Zeichenbereich) -------------------------------------------------------------------
# Ein freies Objekt der Art „zeichenbereich“, das Formen aufnimmt: ist es gewählt, kommt eine Form aus der Formen-Klappe hinein statt als eigenes
# Objekt aufs Blatt. Die Formen stehen als ``kinder`` (Form, Lage x/y, Größe in Bildpunkten) in den Daten des Bereichs und werden bei jeder
# Änderung neu gezeichnet (``frei_objekt._zeichenbereich_zeichnen``); der gestrichelte Rand zeigt den Bereich.
ZB_VERSATZ = 24                                                   # jede neue Form etwas rechts unterhalb der vorigen


ZB_RAND = 8                                                       # Abstand der ersten Form zum Rand des Bereichs


def zeichenbereich_einfuegen(ed):
    """Einen leeren Zeichenbereich als freies Objekt einfügen (Größe: ``STANDARD_MASS["zeichenbereich"]``, höchstens die Inhaltsbreite). → Id."""
    return einfuegen_aus_frei_objekt(ed, "zeichenbereich", {"kinder": []})


def in_zeichenbereich(ed, form: str) -> bool:
    """Form in den gewählten Zeichenbereich setzen; False, wenn keiner gewählt ist (dann kommt die Form als eigenes Objekt aufs Blatt)."""
    z = ziel(ed)
    if z is None or z[0] != "zeichenbereich":
        return False
    d, a = z[1], z[3]
    b, h = int(a["b"]), int(a["h"])
    kinder = list(d.get("kinder", []))
    kb, kh = (min(240, b - 2 * ZB_RAND), 60) if K.ist_linie(form) else (min(160, b - 2 * ZB_RAND), min(120, h - 2 * ZB_RAND))
    n = len(kinder)
    x = ZB_RAND + (n * ZB_VERSATZ) % max(1, b - kb - 2 * ZB_RAND)
    y = ZB_RAND + (n * ZB_VERSATZ) % max(1, h - kh - 2 * ZB_RAND)
    kinder.append({"form": form, "x": x, "y": y, "breite": kb, "hoehe": kh})
    return aendern_aus_frei_objekt(ed, "zeichenbereich", kinder=kinder)
