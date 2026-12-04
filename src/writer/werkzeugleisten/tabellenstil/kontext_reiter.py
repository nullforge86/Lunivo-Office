"""Kontext-Reiter „Tabellenstil“ neben „Tabellentools“ (gleicher Kontext: beide erscheinen, wenn die Schreibmarke in einer Tabelle steht).

Gruppen wie in der Vorlage: Stilgalerie mit Schattierung und Rahmen; Rahmenstift mit Tabelle zeichnen, Multidiagonaler Zelle und
Radiergummi; Tabellenformat löschen."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k

TABELLENSTIL = {"name": "Tabellenstil", "kontext": "tabelle", "gruppen": [
    {"name": "Tabellenformatvorlagen", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        {"feld": "tsGalerie", "name": "Tabellenformatvorlagen"},
        _k("toenung", "Schattierung", klappe="tabelleSchattierung", text=True),
        _k("rahmen", "Rahmen", klappe="tsRahmen", text=True)]},
    {"name": "Rahmen zeichnen", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        {"feld": "tsLinienart", "name": "Linienart"},
        {"feld": "tsStaerke", "name": "Linienstärke und Linienfarbe"},
        _k("tabelleZeichnen", "Tabelle zeichnen", "tabelleZeichnen", text=True),
        _k("square-slash", "Multidiagonale Zelle zeichnen", "tsMultidiagonale", text=True),
        _k("tabelleRadierer", "Radiergummi", "tabelleRadierer", True)]},
    {"name": "Format", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleLoeschen", "Tabellenformat löschen", "tsFormatLoeschen", True)]},
]}
