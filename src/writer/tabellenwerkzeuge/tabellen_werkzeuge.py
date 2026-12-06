"""Kontext-Reiter „Tabellentools“ (erscheint, wenn die Schreibmarke in einer Tabelle steht)."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k


# Aufgebaut wie „Einfügen“: zuerst je Gruppe ein Gruppen-Icon, nach dem Klick die Befehle der Gruppe. Die Menüs „Einfügen“ und „Löschen“ kommen aus
# ``vcl/oberflaeche/widgets/tabellenwerkzeuge/tabellenaktionen.py`` (dieselbe Definition wie Mini-Leiste und Kontextmenü)
TABELLENTOOLS = {"name": "Tabellentools", "kontext": "tabelle", "uebersicht": True, "gruppen": [
    {"name": "Tabelle", "symbol": "tabelle", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleEigenschaften", "Tabelleneigenschaften", "tabelleEigenschaften", text=True),
        _k("tabelleGitternetz", "Gitternetzlinien anzeigen", "tabelleGitternetz", haken=True, text=True),
        _k("tabelleZeichnen", "Tabelle zeichnen", "tabelleZeichnen", text=True),
        _k("tabelleRadierer", "Radiergummi", "tabelleRadierer", text=True),
        _k("umbruch", "In den Textfluss", "tabelleImFluss", text=True)]},
    {"name": "Zeilen und Spalten", "kachel": "Zeilen & Spalten", "symbol": "tabelleEinfuegen", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleEinfuegen", "Einfügen", klappe="tabelleEinfuegenAktionen", gross=True),
        _k("tabelleLoeschen", "Löschen", klappe="tabelleLoeschenAktionen", gross=True)]},
    {"name": "Zellen", "kachel": "Zellen & Teilen", "symbol": "tabelleVerbinden", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("tabelleVerbinden", "Zellen zusammenführen", "tabelleVerbinden", gross=True),
        _k("tabelleTabelleTeilen", "Tabelle teilen", klappe="tabelleTeilenArten", gross=True),
        _k("tabelleTeilen", "Zellen teilen", "tabelleTeilen", gross=True),
        _k("tabelleAutoAnpassen", "AutoAnpassen", klappe="tabelleAutoAnpassen", gross=True)]},
    {"name": "Zellengröße", "symbol": "tabelleAutoAnpassen", "felder": "masse", "praefix": "tab_", "befehl": "tabelleMasse", "verhaeltnis": False,
     "ohne_titel": True, "knoepfe": []},
    {"name": "Schrift", "symbol": "schriftfarbe", "felder": "tab_zeile", "ohne_titel": True, "knoepfe": [  # dieselben Befehle wie im Reiter „Start“
        {"zeilenumbruch": True},
        _k("F", "Fett", "fett"),
        _k("K", "Kursiv", "kursiv"),
        _k("U", "Unterstrichen", "unter", klappe="unterstrichKlappe"),
        _k("schriftfarbe", "Schriftfarbe", "schriftfarbeJetzt", klappe="schriftfarbeKlappe"),
        _k("marker", "Hervorheben", "hervorhebenJetzt", klappe="hervorhebenKlappe")]},
    {"name": "Ausrichtung", "symbol": "zelleMitte", "ohne_titel": True, "knoepfe": [
        _k("zelleOben", "Oben ausrichten", "zelleOben"),
        _k("zelleMitte", "Mittig ausrichten", "zelleMitte"),
        _k("zelleUnten", "Unten ausrichten", "zelleUnten"),
        _k("links", "Links im Feld", "zelleLinks"),
        _k("mitte", "Zentriert im Feld", "zelleZentriert"),
        _k("rechts", "Rechts im Feld", "zelleRechts"),
        _k("tabelleTextrichtung", "Textrichtung", klappe="tabelleTextrichtung")]},
    {"name": "Daten", "kachel": "Daten & Formeln", "symbol": "formel", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("formel", "Formel", "tabelleFormel", gross=True),
        _k("formel", "Schnelle Kalkulation", klappe="tabelleSchnellrechnen", gross=True),
        _k("kopfz", "Überschriften wiederholen", "tabelleKopfWiederholen", text=True),
        _k("file-text", "Tabelle in Text konvertieren", "tabelleInText", text=True),
        _k("sortieren", "Sortieren", "tabelleSortieren", gross=True),
        _k("tabelleWahl", "Auswählen", klappe="tabelleAuswaehlen", gross=True)]},
]}
