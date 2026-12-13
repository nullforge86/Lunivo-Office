"""Schreiben direkt im gewählten Objekt (WordArt, Textfeld oder Form) — ohne eigenes Eingabefeld: Tasten, Maus und Eingabemethode gehen von der
Dokumentansicht über die Steuerschicht an das Framework (``writer.funktionen.ansicht.objekttext_*``); Text, Schreibmarke und Markierung rechnet und
zeichnet der Kern. Hier stehen Beginn und Ende sowie der gemeinsame Weg der Zeichenknöpfe (Texttools, Start, Minileiste, Tastenkürzel)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import aendern_innen, kette_aktualisieren
from writer.anbindung import text_arten, zeichen_schluessel
from writer.funktionen import ansicht as AN
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_OBJEKTTEXT_VORGABE_PT, SCHRIFT_WORDART_VORGABE_PT


def _basis(d: dict, art: str) -> dict:
    """Grundformat des Objekttexts."""
    if art == "form":                                                # bei einer Form ist „fuell“ ihre Füllung; die Farbe ihres Textes steht in „farbe“
        d = {**d, "fuell": d.get("farbe")}
    return {k: d.get(k, True if (k == "fett" and art == "wordart") else None) for k in zeichen_schluessel()}


def bearbeiten_starten(ed) -> bool:
    """Schreibt direkt im gewählten Objekt (WordArt, Textfeld oder Form): Eingabe, Markieren, Rückschritt und Enter (neue Zeile) wirken wie im Text;
    Esc oder ein Klick neben das Objekt beendet. Die Zeichenknöpfe (Texttools, Start, Minileiste, Strg+F/K/U) wirken auf die Markierung, ohne
    Markierung auf das ganze Objekt (``format_anwenden``); nach dem Markieren mit der Maus erscheint die Minileiste."""
    t = _textobjekt(ed)
    o = ed.objekt_gewaehlt() if t is not None else None
    if o is None or not AN.objekttext_beginnen(ed.kennung, o.id, alles=o.art == "wordart"):
        return False
    ed.ansicht.setFocus()
    ed.ansicht.nach_bewegung()
    return True


def nach_dem_schreiben(ed, objekt_id: int) -> None:
    """Nach dem Schreiben im Objekt: der Text einer Kette verknüpfter Textfelder wird neu auf die Felder verteilt."""
    o = ed.objekt_gewaehlt() if hasattr(ed, "objekt_gewaehlt") else None
    if o is not None and o.id == objekt_id and (o.daten.get("daten") or {}).get("weiter"):
        kette_aktualisieren(ed)


def bearbeiten_beenden(ed) -> None:
    """Texteingabe beenden."""
    ed.ansicht.objekttext_beenden()


# ---- Zeichen- und Absatzformat des Objekttexts: der gemeinsame Weg von Texttools, Start, Minileiste und Tastenkürzeln ----------------------------
def _textobjekt(ed) -> tuple[str, dict] | None:
    """(Art, Daten) des gewählten Objekts mit Text, ohne sein Bild zu laden (für die häufigen Zustandsabfragen); sonst None."""
    o = ed.objekt_gewaehlt() if hasattr(ed, "objekt_gewaehlt") else None
    if o is None or not (o.art in text_arten() or o.art == "form"):
        return None
    return o.art, dict(o.daten.get("daten") or {})


def objekttext_art(ed) -> str | None:
    """Art des gewählten Objekts mit Text (WordArt, Textfeld, Form — auch während darin geschrieben wird); sonst None."""
    t = _textobjekt(ed)
    return t[0] if t is not None else None


def laufend(ed) -> bool:
    """Wahr, solange im Text eines Objekts geschrieben wird."""
    return AN.objekttext_laufend(ed.kennung) is not None


def objekttext_markiert(ed) -> bool:
    """Wahr, wenn beim Schreiben im Objekt Text markiert ist."""
    s = AN.objekttext_stand(ed.kennung)
    return s is not None and s.objekt_id is not None and s.anker != s.kopf


def auswahl_daten(ed) -> dict | None:
    """Das wirksame Zeichenformat der Markierung (oder an der Schreibmarke) im Objekttext, für den Zustand der Knöpfe der Texttools; ``None``, wenn
    nicht im Objekt geschrieben wird."""
    s = AN.objekttext_stand(ed.kennung)
    t = _textobjekt(ed)
    if s is None or t is None:
        return None
    return {**_basis(t[1], t[0]), **s.format}


def format_anwenden(ed, **kw) -> bool:
    """Angaben der Texttools (Schlüssel wie im Objekt: fett, pt, fuell …) auf das gewählte Objekt mit Text. Beim Schreiben im Objekt gelten
    Zeichenformate der Markierung, ohne Markierung dem ganzen Text (Framework); Absatz- und Objektangaben gelten dem ganzen Objekt. Bei einer Form ist
    ``fuell`` ihre Füllung: die Farbe ihres Textes steht in ``farbe`` (leer = automatisch). → False, wenn kein Objekt mit Text gewählt ist."""
    t = _textobjekt(ed)
    if t is None:
        return False
    art = t[0]
    if laufend(ed) and kw and all(k in zeichen_schluessel() for k in kw):
        return ed.ansicht._befehl(lambda: AN.objekttext_formatieren(ed.kennung, kw))
    if art == "form" and "fuell" in kw:
        kw["farbe"] = kw.pop("fuell") or None
    return aendern_innen(ed, art, **kw)


# Zeichenformat des Fließtexts (Modellnamen) ↔ Schlüssel des Objekttexts; ``fett``, ``kursiv`` und ``durch`` aus heißt ``False`` (WordArt ist sonst fett)
_AUS_MODELL = {"fett": "fett", "kursiv": "kursiv", "durchgestrichen": "durch", "schrift": "schrift", "groesse_pt": "pt", "farbe": "fuell", "marker": "hervor"}


def zeichenformat_anwenden(ed, aenderung: dict) -> bool:
    """Zeichenformat in Modellnamen (Start, Minileiste, Tastenkürzel) auf das gewählte Objekt mit Text; Unbekanntes bleibt weg.
    → False, wenn kein Objekt mit Text gewählt ist (dann gilt es dem Fließtext)."""
    if objekttext_art(ed) is None:
        return False
    kw: dict = {}
    for k, v in aenderung.items():
        if k == "unterstrichen":
            kw["unter"] = "einfach" if v else None
        elif k == "hoch_tief":
            kw["hoch"], kw["tief"] = (True if v == "hoch" else None), (True if v == "tief" else None)
        elif k in _AUS_MODELL:
            kw[_AUS_MODELL[k]] = (v or False) if k in ("fett", "kursiv", "durchgestrichen") else v
    if aenderung.get("unter_art") and kw.get("unter"):         # Art der Unterstreichung (Start, Fenster „Schriftart“); ohne Angabe „einfach“
        kw["unter"] = aenderung["unter_art"]
    if "unter_farbe" in aenderung:
        kw["unterfarbe"] = aenderung["unter_farbe"]
    if kw:
        format_anwenden(ed, **kw)
    return True


def zeichenformat_lesen(ed) -> dict | None:
    """Das wirksame Zeichenformat des gewählten Objekttexts (in der Markierung, sonst des ganzen Textes) in Modellnamen; None ohne Objekt mit Text."""
    t = _textobjekt(ed)
    if t is None:
        return None
    art = t[0]
    d = auswahl_daten(ed) or _basis(t[1], art)
    z: dict = {"schrift": d.get("schrift") or "Liberation Sans",
               "groesse_pt": float(d.get("pt") or (SCHRIFT_WORDART_VORGABE_PT if art == "wordart" else SCHRIFT_OBJEKTTEXT_VORGABE_PT))}
    for k, modell in (("fett", "fett"), ("kursiv", "kursiv"), ("unter", "unterstrichen"), ("durch", "durchgestrichen")):
        if d.get(k):
            z[modell] = True
    if isinstance(d.get("unter"), str) and d["unter"] != "einfach":
        z["unter_art"] = d["unter"]
    if d.get("unter") and d.get("unterfarbe"):
        z["unter_farbe"] = d["unterfarbe"]
    if d.get("hoch") or d.get("tief"):
        z["hoch_tief"] = "hoch" if d.get("hoch") else "tief"
    if d.get("fuell"):
        z["farbe"] = d["fuell"]
    if d.get("hervor"):
        z["marker"] = d["hervor"]
    return z


def liste_lesen(ed) -> dict | None:
    """Liste des gewählten Objekttexts (Angaben wie im Fenster „Nummerierung und Aufzählungszeichen“); None ohne Liste."""
    t = _textobjekt(ed)
    spec = t[1].get("liste") if t is not None else None
    return spec if isinstance(spec, dict) else None


def ausrichtung_lesen(ed) -> str | None:
    """Ausrichtung des gewählten Objekttexts (``links`` … ``block``); None ohne Objekt mit Text."""
    t = _textobjekt(ed)
    if t is None:
        return None
    art, d = t
    ausr = d.get("ausr") or ("mitte" if art == "form" else "links")
    return "block" if ausr == "verteilt" else ausr
