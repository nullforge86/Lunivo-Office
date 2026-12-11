"""Formen daten: aus ``vcl.oberflaeche.rendering.formen.bedienung.formen`` herausgelöst."""
from __future__ import annotations
from core.formatierung.farben import Farbe


FORMEN_STANDARD = {"fuell": Farbe.AKZENT_DUNKEL, "linie": "#1f3864", "strich": 2.0, "text": ""}


VORLAGEN = [("Blau", Farbe.AKZENT_DUNKEL, "#1f3864", 2.0), ("Grün", "#6bbf59", "#2d6a1f", 2.0), ("Orange", "#f4a259", "#9c4f0a", 2.0),
            ("Rot", "#e5645f", "#8c1d18", 2.0), ("Grau", "#ced4da", "#495057", 2.0), ("Nur Kontur", "", "#1f3864", 2.5),
            ("Dunkel", "#2b2d42", Farbe.SCHWARZ, 1.5), ("Hell mit dicker Kontur", "#fff3bf", "#e67700", 5.0)]


GRUPPEN_ABSTAND = 8


def gruppe_lage(kinder: list[dict]) -> tuple[float, float, list[tuple[float, float]]]:
    """Formgruppe im Text: die Formen nebeneinander (Abstand ``GRUPPEN_ABSTAND``), senkrecht mittig. → (Breite, Höhe, Lage (x, y) jeder Form)."""
    breiten, hoehen = [float(k.get("breite") or 0) for k in kinder], [float(k.get("hoehe") or 0) for k in kinder]
    h = max(hoehen, default=0.0)
    lagen, x = [], 0.0
    for b_, h_ in zip(breiten, hoehen):
        lagen.append((x, (h - h_) / 2))
        x += b_ + GRUPPEN_ABSTAND
    return sum(breiten) + GRUPPEN_ABSTAND * max(0, len(kinder) - 1), h, lagen


def form_daten(o: dict, breite: float, hoehe: float) -> dict:
    """Formdaten aus Vorgaben, gespeicherten Werten und Maßen."""
    d = dict(FORMEN_STANDARD); d.update(o.get("daten", {}))
    d["breite"], d["hoehe"] = int(round(breite)), int(round(hoehe))
    return d


FO_SCHLUESSEL = {"fuell": "form_fuell", "linie": "form_linie", "strich": "form_strich", "text": "text", "form": "form",
                  "breite": "breite", "hoehe": "hoehe"}


def formtext_daten(d: dict) -> dict:
    """Die Angaben des Textes einer Form für den Textsatz: ``fuell`` ist ihre Füllung und gehört nicht zum Text; die Farbe des Textes steht in ``farbe``
    (leer = automatisch) und ist im Satz seine Füllung; ohne Angabe steht der Text in der Mitte."""
    t = {k: v for k, v in d.items() if k not in ("fuell", "farbe")}
    if d.get("farbe"):
        t["fuell"] = d["farbe"]
    t["ausr"] = d.get("ausr") or "mitte"
    return t


