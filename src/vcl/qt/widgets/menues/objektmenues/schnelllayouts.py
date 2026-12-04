"""Schnelllayouts der Diagramme: die Vorgaben und ihre Reihenfolge in der Anzeige."""
from __future__ import annotations

_E0 = {"achsen": True, "achsentitel": False, "datentabelle": False, "fehlerindikatoren": False, "gitter": True, "trendlinie": False}


SCHNELLLAYOUTS = [
    ("Layout 1: Titel, Legende unten", {"titel_an": True, "legende": True, "legende_pos": "unten", "labels": False}),
    ("Layout 2: Titel, Legende rechts", {"titel_an": True, "legende": True, "legende_pos": "rechts", "labels": False}),
    ("Layout 3: Titel, Legende oben", {"titel_an": True, "legende": True, "legende_pos": "oben", "labels": False}),
    ("Layout 4: Datenbeschriftungen, ohne Legende", {"titel_an": True, "legende": False, "legende_pos": "unten", "labels": True}),
    ("Layout 5: Legende links, Datenbeschriftungen", {"titel_an": True, "legende": True, "legende_pos": "links", "labels": True}),
    ("Layout 6: nur das Diagramm", {"titel_an": False, "legende": False, "legende_pos": "unten", "labels": False}),
    ("Layout 7: Datentabelle, Legende unten", {"titel_an": True, "legende": True, "legende_pos": "unten", "labels": False,
                                              "elemente": {**_E0, "datentabelle": True}}),
    ("Layout 8: Achsentitel, Legende rechts", {"titel_an": True, "legende": True, "legende_pos": "rechts", "labels": False,
                                              "elemente": {**_E0, "achsentitel": True}}),
    ("Layout 9: Achsentitel, Datenbeschriftungen, ohne Gitternetz", {"titel_an": True, "legende": False, "legende_pos": "unten", "labels": True,
                                                                    "elemente": {**_E0, "achsentitel": True, "gitter": False}}),
    ("Layout 10: Trendlinie, Legende unten", {"titel_an": True, "legende": True, "legende_pos": "unten", "labels": False,
                                             "elemente": {**_E0, "trendlinie": True}}),
    ("Layout 11: Datenbeschriftungen, Legende rechts, ohne Gitternetz", {"titel_an": True, "legende": True, "legende_pos": "rechts",
                                                                         "labels": True, "elemente": {**_E0, "gitter": False}}),
    # Nummer 11 bis 18: neu, nur für die elf Kacheln der Vorlage (Foto Diagramm, Schnelllayout), die es noch nicht gab
    ("Layout 12: Titel, Legende oben, Datenbeschriftungen, ohne Achsen und Gitternetz",
     {"titel_an": True, "legende": True, "legende_pos": "oben", "labels": True, "elemente": {**_E0, "achsen": False, "gitter": False}}),
    ("Layout 13: Datenbeschriftungen, Legende unten, ohne Titel und Gitternetz",
     {"titel_an": False, "legende": True, "legende_pos": "unten", "labels": True, "elemente": {**_E0, "gitter": False}}),
    ("Layout 14: Titel, Achsentitel, Datentabelle, ohne Legende",
     {"titel_an": True, "legende": False, "legende_pos": "unten", "labels": False, "elemente": {**_E0, "achsentitel": True, "datentabelle": True}}),
    ("Layout 15: Titel, Achsentitel, Datenbeschriftungen, ohne Legende",
     {"titel_an": True, "legende": False, "legende_pos": "unten", "labels": True, "elemente": {**_E0, "achsentitel": True}}),
    ("Layout 16: Achsentitel, Legende rechts, ohne Titel",
     {"titel_an": False, "legende": True, "legende_pos": "rechts", "labels": False, "elemente": {**_E0, "achsentitel": True}}),
    ("Layout 17: Titel, Achsentitel, ohne Legende und Gitternetz",
     {"titel_an": True, "legende": False, "legende_pos": "unten", "labels": False, "elemente": {**_E0, "achsentitel": True, "gitter": False}}),
    ("Layout 18: Titel, Datenbeschriftungen, Legende rechts",
     {"titel_an": True, "legende": True, "legende_pos": "rechts", "labels": True, "elemente": _E0}),
    ("Layout 19: Legende rechts, ohne Titel",
     {"titel_an": False, "legende": True, "legende_pos": "rechts", "labels": False, "elemente": _E0}),
]


# Anzeigereihenfolge der Kacheln im Popup (Foto der Vorlage, von links nach rechts, Zeile für Zeile): Platz → Nummer in ``SCHNELLLAYOUTS``.
# Die Nummern selbst bleiben stabil (sie stehen in gespeicherten Dokumenten); nur die Anzeige folgt dem Foto.
SCHNELLLAYOUT_ANZEIGE = (1, 11, 0, 12, 13, 14, 15, 16, 7, 17, 18)


# Schnelllayouts: (Name, Angaben) — jedes setzt Titel, Legende und Beschriftungen zugleich
# Layouts 1 bis 6 (Nummer 0 bis 5) sind in gespeicherten Dokumenten bekannt und behalten ihre Bedeutung; neue werden nur hinten angelegt.
# ``elemente`` setzt die Zusatzelemente vollständig (Aufbau: ``diagramm_zusatz.STANDARD_ELEMENTE``); fehlt es, bleiben sie unverändert.
