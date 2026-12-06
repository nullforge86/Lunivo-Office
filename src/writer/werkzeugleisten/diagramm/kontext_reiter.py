"""Kontext-Reiter „Diagrammtools“ nach der Vorlage (erscheint bei markiertem Diagramm, Kontext ``diagramm``).

Aufgebaut wie „Einfügen“: je Gruppe ein Gruppen-Icon. Diagrammelemente (Diagrammelement hinzufügen ▾, Schnelllayout ▾, Farbe ändern ▾);
Diagrammtyp (Diagrammtyp ändern – Fenster, aktuelle Art vorgewählt – mit zehn Typ-Knöpfen); Daten (auswählen ▾, bearbeiten); Diagrammbereich
(Auswahlfeld mit „Formatieren“ und „Formatvorlage zurücksetzen“). Die Schnellwahl der Diagrammstile bleibt immer sichtbar.
Hier steht nur, welche Knöpfe es gibt und welchen Befehl oder welche Klappe sie tragen; was eine Klappe zeigt, beschreibt das Framework
(``framework.befehle.diagramm``), gebaut wird sie in ``vcl/oberflaeche/widgets/ribbon/diagramm``."""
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

DIAGRAMMTOOLS = {"name": "Diagrammtools", "kontext": "diagramm", "uebersicht": True, "gruppen": [
    {"name": "Elemente", "kachel": "Diagrammelemente", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("diagrammteil", "Diagrammelement hinzufügen", None, True, klappe="diagrammElement"),
        _k("layout-template", "Schnelllayout", None, True, klappe="diagrammSchnelllayout"),
        _k("palette", "Farbe ändern", None, True, klappe="diagrammFarben")]},
    {"name": "Diagrammtyp", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("chart-no-axes-combined", "Diagrammtyp ändern", "diagrammTypAendern", True)]
        + [_k(symbol, TYP_VORSATZ + name, befehl, kurz=name, **({"klappe": klappe} if klappe else {}))
           for symbol, name, klappe, befehl in TYP_KNOEPFE]},
    {"name": "Daten", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleWahl", "Daten auswählen", "diagrammDatenAuswaehlen", True),          # beide öffnen wie in der Vorlage die Tabelle im Tabellenprogramm
        _k("square-pen", "Daten bearbeiten", "diagrammDatenBearbeiten", True)]},
    {"name": "Bereich", "kachel": "Diagrammbereich", "symbol": "pinsel", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        {"feld": "diagrammBereich"}]},
    {"name": "Diagrammstile", "immer": True, "ohne_titel": True, "galerie": "diagrammStile", "knoepfe": []},
]}
