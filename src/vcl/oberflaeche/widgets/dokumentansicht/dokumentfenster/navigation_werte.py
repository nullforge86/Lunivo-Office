"""Navigationsleiste: Titel der Felder und die Auswahllisten für Sortierung, Anzeige und Schrift."""
from __future__ import annotations


TITEL = {"suche": "Suchen und ersetzen", "kommentare": "Kommentare", "ueberschriften": "Überschriften", "abschnitte": "Abschnitte", "lesezeichen": "Lesezeichen", "aenderungen": "Änderungen",
         "noten": "Noten", "vorlesen": "Vorlesen"}


# Reiterzeile im Kopf der Felder wie in der Vorlage: Inhalt (Überschriften), Abschnitte, Lesezeichen — (Feld, Symbol). Die Suche hat ihren eigenen
# Knopf in der Randleiste und steht deshalb nicht noch einmal hier.
REITER = (("ueberschriften", "gliederung"), ("abschnitte", "navigation"), ("lesezeichen", "bookmark"))
NAVIGATION = tuple(feld for feld, _ in REITER)      # die Felder hinter dem einen Knopf „Navigation“ der Randleiste


SORTIERUNG = (("neu", "Neueste zuerst"), ("alt", "Älteste zuerst"), ("az", "Verfasser (A–Z)"), ("za", "Verfasser (Z–A)"),
              ("oben", "Von oben"), ("unten", "Von unten"))


ANZEIGE = (("offen", "Offen"), ("geloest", "Gelöst"), ("alle", "Alle"))
SCHRIFT = (("klein", "Klein", 9.0), ("mittel", "Mittelgroß", 10.5), ("gross", "Groß", 13.0))
