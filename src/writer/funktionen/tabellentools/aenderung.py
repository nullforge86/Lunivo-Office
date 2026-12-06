"""Aus den Werten des Fensters „Tabelleneigenschaften“ die Änderung bestimmen (Qt-frei): nur was sich unterscheidet."""
from __future__ import annotations

_RAENDER = ("polster_oben", "polster_unten", "polster_links", "polster_rechts")


def aenderung(alt, neu: dict) -> dict:
    """``alt``: der Stand (``eigenschaften``); ``neu``: die Werte des Fensters unter denselben Namen."""
    tabelle: dict = {}
    if (neu["breite_art"], neu["breite"]) != (alt.breite_art, alt.breite):
        tabelle["breite_art"] = neu["breite_art"]
        tabelle["breite"] = neu["breite"] if neu["breite_art"] != "auto" else None
    if neu["ausrichtung"] != alt.ausrichtung:
        tabelle["ausrichtung"] = neu["ausrichtung"]
    for name in ("einzug_links", "zellabstand"):
        if neu[name] != getattr(alt, name):
            tabelle[name] = neu[name] or None
    if neu["zellpolster"] != alt.zellpolster:
        tabelle["zellpolster"] = neu["zellpolster"]
    for name in ("alt_titel", "alt_text"):
        if neu[name] != getattr(alt, name):
            tabelle[name] = neu[name] or None
    if neu["umgebend"] != alt.umgebend or (neu["umgebend"] and (neu["frei_x"], neu["frei_y"]) != (alt.frei_x, alt.frei_y)):
        tabelle["frei_x"] = neu["frei_x"] if neu["umgebend"] else None
        tabelle["frei_y"] = neu["frei_y"] if neu["umgebend"] else None
    if neu["kopfzeilen"] != alt.kopfzeilen:
        tabelle["kopfzeilen"] = neu["kopfzeilen"] or None
    if tuple(neu["zeilen_exakt"]) != alt.zeilen_exakt:
        tabelle["zeilenhoehe_exakt"] = sorted(neu["zeilen_exakt"]) or None
    zelle: dict = {}
    if neu["vertikal"] != alt.vertikal:
        zelle["vertikal"] = neu["vertikal"]
    if neu["zellraender"] != alt.zellraender:
        zelle.update(zip(_RAENDER, neu["zellraender"] or (None,) * len(_RAENDER)))
    return {"tabelle": tabelle, "zelle": zelle,
            "zeilen": {i: h for i, (h, a) in enumerate(zip(neu["zeilenhoehen"], alt.zeilenhoehen)) if h != a},
            "spalten": {i: b for i, (b, a) in enumerate(zip(neu["spaltenbreiten"], alt.spaltenbreiten)) if b != a}}
