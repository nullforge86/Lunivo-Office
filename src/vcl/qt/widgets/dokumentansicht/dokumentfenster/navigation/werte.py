"""Navigationsleiste: Titel der Felder und die Auswahllisten für Sortierung, Anzeige und Schrift."""
from __future__ import annotations


TITEL = {"suche": "Suchen und ersetzen", "kommentare": "Kommentare", "ueberschriften": "Überschriften", "aenderungen": "Änderungen",
         "noten": "Noten", "vorlesen": "Vorlesen"}


SORTIERUNG = (("neu", "Neueste zuerst"), ("alt", "Älteste zuerst"), ("az", "Verfasser (A–Z)"), ("za", "Verfasser (Z–A)"),
              ("oben", "Von oben"), ("unten", "Von unten"))


ANZEIGE = (("offen", "Offen"), ("geloest", "Gelöst"), ("alle", "Alle"))
SCHRIFT = (("klein", "Klein", 9.0), ("mittel", "Mittelgroß", 10.5), ("gross", "Groß", 13.0))
