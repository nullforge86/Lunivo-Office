"""Diagrammelemente mit ihren Varianten: was das Menü „Diagrammelement hinzufügen“ je Element anbietet, was gerade gilt und was eine Wahl ändert.

Die Varianten liegen neben den Schaltern in ``daten["elemente"]`` (jeder Schlüssel darf fehlen, dann gilt der bisherige Zustand):
``achse_h``/``achse_v``, ``achsentitel_h``/``achsentitel_v``            einzelne Achse statt beider (ohne Angabe: ``achsen`` / ``achsentitel``)
``gitter_h``/``gitter_v``, ``gitter_hilf_h``/``gitter_hilf_v``          Haupt- und Hilfsgitter je Richtung (ohne Angabe: ``gitter`` für die Linien der Wertachse)
``datentabelle_art``   ``mit`` | ``ohne`` (Legendensymbole)             ``fehler_art``   ``standardfehler`` | ``prozent`` | ``abweichung``
``trend_art``          ``linear`` | ``exponentiell`` | ``prognose`` | ``gleitend``
``labels_lage``        ``zentriert`` | ``ende_innen`` | ``basis_innen`` | ``ende_aussen``        ``titel_lage``   ``ueber`` | ``ueberlagert``
Titel, Legende und Datenbeschriftungen bleiben in ``titel_an``, ``legende``/``legende_pos`` und ``labels``. Reine Daten, keine Oberfläche."""
from __future__ import annotations

from core.diagramme.daten.diagramm_zusatz import STANDARD_ELEMENTE

# (Element, Name im Menü, ((Schlüssel, Name), …)) in der Reihenfolge der Vorlage
ELEMENT_MENUE = (
    ("achsen", "Achse", (("achse_h", "Horizontale Primärachse"), ("achse_v", "Vertikale Primärachse"))),
    ("achsentitel", "Achsentitel", (("achsentitel_h", "Horizontale Primärachse"), ("achsentitel_v", "Vertikale Primärachse"))),
    ("titel", "Diagrammtitel", (("aus", "Keine"), ("ueber", "Über Diagramm"), ("ueberlagert", "Zentrierte Überlagerung"))),
    ("datenbeschriftung", "Datenbeschriftungen", (("aus", "Keine"), ("zentriert", "Zentriert"), ("ende_innen", "Ende innerhalb"),
                                                  ("basis_innen", "Basis innerhalb"), ("ende_aussen", "Ende außerhalb"))),
    ("datentabelle", "Datentabelle", (("aus", "Keine"), ("mit", "Mit Legendensymbolen"), ("ohne", "Ohne Legendensymbole"))),
    ("fehlerindikatoren", "Fehlerindikatoren", (("aus", "Keine"), ("standardfehler", "Standardfehler"), ("prozent", "Prozent"),
                                               ("abweichung", "Standardabweichung"))),
    ("gitter", "Gitternetzlinien", (("gitter_h", "Primäres Hauptgitter horizontal"), ("gitter_v", "Primäres Hauptgitter vertikal"),
                                   ("gitter_hilf_h", "Primäres Hilfsgitter horizontal"), ("gitter_hilf_v", "Primäres Hilfsgitter vertikal"))),
    ("legende", "Legende", (("aus", "Keine"), ("rechts", "Rechts"), ("oben", "Oben"), ("links", "Links"), ("unten", "Unten"))),
    ("trendlinie", "Trendlinie", (("aus", "Keine"), ("linear", "Linear"), ("exponentiell", "Exponential"), ("prognose", "Lineare Prognose"),
                                 ("gleitend", "Gleitender Durchschnitt"))),
)
# Elemente, deren Untermenü aus einzelnen Schaltern besteht (mehrere zugleich); bei den übrigen gilt genau eine Wahl
ELEMENT_SCHALTER = ("achsen", "achsentitel", "gitter")
# Element → Schlüssel seiner Variante in ``elemente`` (nur Elemente, die dort einen Schalter und eine Variante haben)
_VARIANTE = {"datentabelle": "datentabelle_art", "fehlerindikatoren": "fehler_art", "trendlinie": "trend_art"}
_VORGABE = {"datentabelle": "mit", "fehlerindikatoren": "an", "trendlinie": "linear"}
_SCHLUESSEL = {element: tuple(k for k, _name in wahl) for element, _name, wahl in ELEMENT_MENUE}


def _waagrecht(d: dict) -> bool:
    """Wahr, wenn das Diagramm ein Balkendiagramm (waagrecht) ist."""
    return str(d.get("art") or "").startswith("balken")


def elemente_aufgeloest(el: dict, waagrecht: bool) -> dict:
    """Die Varianten mit ihren Vorgaben: jede Achse, jeder Achsentitel und jedes Gitter einzeln, dazu die Arten und Lagen.

    Ohne eigene Angabe gelten die Schalter ``achsen``, ``achsentitel`` und ``gitter``; ``gitter`` meint die Linien an den Marken der Wertachse
    (waagerechte Linien, bei Balkendiagrammen senkrechte)."""
    achsen, titel, gitter = bool(el.get("achsen")), bool(el.get("achsentitel")), bool(el.get("gitter"))
    return {"achse_h": bool(el.get("achse_h", achsen)), "achse_v": bool(el.get("achse_v", achsen)),
            "achsentitel_h": bool(el.get("achsentitel_h", titel)), "achsentitel_v": bool(el.get("achsentitel_v", titel)),
            "gitter_h": bool(el.get("gitter_h", gitter and not waagrecht)), "gitter_v": bool(el.get("gitter_v", gitter and waagrecht)),
            "gitter_hilf_h": bool(el.get("gitter_hilf_h", False)), "gitter_hilf_v": bool(el.get("gitter_hilf_v", False)),
            "datentabelle_symbole": el.get("datentabelle_art") != "ohne", "fehler_art": str(el.get("fehler_art") or ""),
            "trend_art": str(el.get("trend_art") or "linear"), "labels_lage": str(el.get("labels_lage") or "ende_aussen"),
            "titel_lage": str(el.get("titel_lage") or "ueber")}


def element_stand(d: dict, element: str):
    """Was für ``element`` gerade gilt: bei den Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl (``aus``, wenn es fehlt)."""
    el = d.get("elemente") or {}
    voll = elemente_aufgeloest({**STANDARD_ELEMENTE, **el}, _waagrecht(d))
    if element in ELEMENT_SCHALTER:
        return {k: voll[k] for k in _SCHLUESSEL[element]}
    if element == "titel":
        return voll["titel_lage"] if d.get("titel_an", True) else "aus"
    if element == "datenbeschriftung":
        return voll["labels_lage"] if d.get("labels", False) else "aus"
    if element == "legende":
        return (d.get("legende_pos") or "unten") if d.get("legende", True) else "aus"
    if element in _VARIANTE:
        return (el.get(_VARIANTE[element]) or _VORGABE[element]) if el.get(element) else "aus"
    return "aus"


def element_waehlen(d: dict, element: str, wahl: str) -> dict:
    """Die Daten, die eine Wahl im Menü ändert (für ``frei_objekt_aendern``); leer, wenn ``element`` oder ``wahl`` unbekannt ist.

    Schalter-Elemente: ``wahl`` ist der Schlüssel des Schalters (schaltet ihn um) oder ``an``/``aus`` für alle zugleich."""
    el = dict(d.get("elemente") or {})
    if element in ELEMENT_SCHALTER:
        einzeln = _SCHLUESSEL[element]
        if wahl in ("an", "aus"):
            for k in einzeln:
                el.pop(k, None)
            return {"elemente": {**el, element: wahl == "an"}}
        if wahl not in einzeln:
            return {}
        stand = dict(element_stand(d, element))
        stand[wahl] = not stand[wahl]
        return {"elemente": {**el, **stand, element: any(stand.values())}}
    if wahl not in _SCHLUESSEL.get(element, ()):
        return {}
    an = wahl != "aus"
    if element == "titel":
        return {"titel_an": an, **({"elemente": {**el, "titel_lage": wahl}} if an else {})}
    if element == "datenbeschriftung":
        return {"labels": an, **({"elemente": {**el, "labels_lage": wahl}} if an else {})}
    if element == "legende":
        return {"legende": an, **({"legende_pos": wahl} if an else {})}
    return {"elemente": {**el, element: an, **({_VARIANTE[element]: wahl} if an else {})}}
