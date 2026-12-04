"""Kontext-Reiter „Diagrammtools“ nach der Vorlage (erscheint bei markiertem Diagramm, Kontext ``diagramm``).

Gruppen von links nach rechts: Diagrammelement hinzufügen ▾ · Schnelllayout ▾ · Farbe ändern ▾ · Galerie der vier Diagrammstile ·
Diagrammtyp ändern (Fenster, aktuelle Art vorgewählt) mit zehn kleinen Typ-Knöpfen · Daten auswählen ▾ · Daten bearbeiten ·
Auswahlfeld „Diagrammbereich“ mit „Formatieren“ und „Formatvorlage zurücksetzen“.
Hier steht nur, welche Knöpfe es gibt und welchen Befehl oder welche Klappe sie tragen; was eine Klappe zeigt, beschreibt das Framework
(``framework.befehle.diagramm``), gebaut wird sie in ``vcl/qt/widgets/ribbon/diagramm``."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k

# Die kleinen Typ-Knöpfe: (Symbol, Name, Klappe, Befehl). Zeilenweise gelesen wie in der Vorlage: obere Reihe Säule, Balken, Linie, Netz, Kurs —
# untere Reihe Fläche, Kombination, Kreis, Ring, Punkt. Ein Knopf mit Klappe öffnet nur die Galerie seiner Untertypen; „Ring“ hat keine
# Untertypen und setzt die Diagrammart selbst.
TYP_KNOEPFE = (
    ("saeule", "Säule", "diagrammTyp_saeule", None), ("flaeche", "Fläche", "diagrammTyp_flaeche", None),
    ("balkenquer", "Balken", "diagrammTyp_balkenquer", None), ("kombination", "Kombination", "diagrammTyp_kombination", None),
    ("linie", "Linie", "diagrammTyp_linie", None), ("kreis", "Kreis", "diagrammTyp_kreis", None),
    ("netz", "Netz", "diagrammTyp_netz", None), ("donut", "Ring", None, 'diagrammTypSetzen:["ring"]'),
    ("kurs", "Kurs", "diagrammTyp_kurs", None), ("punktwolke", "Punkt (XY)", "diagrammTyp_punktwolke", None),
)
TYP_VORSATZ = "Diagrammtyp: "

DIAGRAMMTOOLS = {"name": "Diagrammtools", "kontext": "diagramm", "gruppen": [
    {"name": "Elemente", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("diagrammteil", "Diagrammelement hinzufügen", None, True, klappe="diagrammElement"),
        _k("layout-template", "Schnelllayout", None, True, klappe="diagrammSchnelllayout"),
        _k("palette", "Farbe ändern", None, True, klappe="diagrammFarben")]},
    {"name": "Diagrammstile", "ohne_titel": True, "galerie": "diagrammStile", "knoepfe": []},
    {"name": "Diagrammtyp", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("chart-no-axes-combined", "Diagrammtyp ändern", "diagrammTypAendern", True)]
        + [_k(symbol, TYP_VORSATZ + name, befehl, **({"klappe": klappe} if klappe else {})) for symbol, name, klappe, befehl in TYP_KNOEPFE]},
    {"name": "Daten", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleWahl", "Daten auswählen", "diagrammDatenAuswaehlen", True),          # beide öffnen wie in der Vorlage die Tabelle im Tabellenprogramm
        _k("square-pen", "Daten bearbeiten", "diagrammDatenBearbeiten", True)]},
    {"name": "Bereich", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        {"feld": "diagrammBereich"}]},
]}
