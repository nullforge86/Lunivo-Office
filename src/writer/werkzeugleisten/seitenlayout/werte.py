"""Feste Werte des Reiters „Seitenlayout“ (Qt-frei): Randvorgaben, Papierformate, Textrichtungen, Absatzabstände und ihre Beschriftungen."""
from __future__ import annotations


class SeitenlayoutWerte:
    # Ränder in Millimetern: (oben, unten, links, rechts)
    """Feste Werte des Reiters Seitenlayout, etwa Randvorgaben."""
    RAND = {"normal": (25, 25, 32, 32), "schmal": (13, 13, 13, 13), "moderat": (25, 25, 19, 19), "breit": (25, 25, 51, 51)}

    # Papierformate in Millimetern: (Breite, Höhe)
    PAPIER = {"a4": (210, 297), "a3": (297, 420), "a5": (148, 210), "b5": (176, 250), "letter": (216, 279),
              "legal": (216, 356), "dinlang": (220, 110), "c5": (229, 162), "c6": (162, 114)}

    RAND_TEXTE = (("normal", "Normal\n25 / 32 mm"), ("schmal", "Schmal\n13 mm"),
                  ("moderat", "Moderat\n25 / 19 mm"), ("breit", "Breit\n25 / 51 mm"))

    RAND_NAMEN = {"normal": "Normal", "schmal": "Schmal", "moderat": "Moderat", "breit": "Breit"}
    PAPIER_NAMEN = {"a4": "A4", "a3": "A3", "a5": "A5", "b5": "B5", "letter": "Letter", "legal": "Legal", "dinlang": "Umschlag DIN lang",
                    "c5": "Umschlag C5", "c6": "Umschlag C6"}

    TEXTRICHTUNGEN = [("waagerecht", "Horizontal"), ("senkrecht_rl", "Vertikal von rechts nach links"),
                      ("senkrecht_lr", "Vertikal von links nach rechts"), ("dreh90", "Gesamten Text um 90 Grad drehen"),
                      ("dreh270", "Gesamten Text um 270 Grad drehen"), ("asiatisch270", "Asiatische Zeichen um 270 Grad drehen")]

    # (Beschriftung, Abstand vor, Abstand nach) in Punkt
    ABSATZABSTAND = [("Standard (0 / 0 pt)", 0, 0), ("Kompakt (0 / 4 pt)", 0, 4), ("Locker (0 / 10 pt)", 0, 10),
                     ("Luftig (6 / 12 pt)", 6, 12), ("Vor und nach 12 pt", 12, 12)]
