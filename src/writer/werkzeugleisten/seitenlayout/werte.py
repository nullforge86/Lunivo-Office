"""Feste Werte des Reiters „Seitenlayout“: Randvorgaben, Papierformate, Textrichtungen, Absatzabstände und ihre Beschriftungen."""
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
    UMSCHLAEGE = ("dinlang", "c5", "c6")      # Papierformate, die Briefumschläge sind (Bild in der Klappe „Größe“)
    PAPIER_NAMEN = {"a4": "A4", "a3": "A3", "a5": "A5", "b5": "B5", "letter": "Letter", "legal": "Legal", "dinlang": "Umschlag DIN lang",
                    "c5": "Umschlag C5", "c6": "Umschlag C6"}

    TEXTRICHTUNGEN = [("waagerecht", "Horizontal"), ("senkrecht_rl", "Vertikal von rechts nach links"),
                      ("senkrecht_lr", "Vertikal von links nach rechts"), ("dreh90", "Gesamten Text um 90 Grad drehen"),
                      ("dreh270", "Gesamten Text um 270 Grad drehen"), ("asiatisch270", "Asiatische Zeichen um 270 Grad drehen")]

    # Fenster „Textrichtung ändern“ wie in der Vorlage: Kachelreihen der Ausrichtung (oben waagerecht, vier gedrehte und senkrechte, unten die
    # gedrehten asiatischen Zeichen), Mustertext der Kacheln und der Vorschau, Namen der Ziele für „Übernehmen für“ je markiertem Textobjekt und
    # für den Fließtext ohne markiertes Textobjekt
    TEXTRICHTUNG_REIHEN = (("waagerecht",), ("dreh270", "senkrecht_rl", "senkrecht_lr", "dreh90"), ("asiatisch270",))
    TEXTRICHTUNG_MUSTER = "Abc"
    TEXTRICHTUNG_ZIELE = {"textfeld": "Markiertes Textfeld", "wordart": "Markiertes WordArt", "form": "Text der markierten Form"}
    TEXTRICHTUNG_DOKUMENTZIELE = (("dokument", "Gesamtes Dokument"), ("ab_hier", "Dokument ab hier"))

    # Genko-Einstellung wie in der Vorlage: Formatvorlagen (Zeilen je Seite, Zeichen je Zeile), Rasterarten, Linienfarbe und Papierformate in Millimetern
    GENKO_FORMATE = ((10, 20), (15, 20), (20, 20), (20, 25))
    GENKO_STANDARD = (20, 20)
    GENKO_ARTEN = (("raster", "Raster"), ("unterstreichen", "Unterstreichen"), ("rahmen", "Rahmen"))
    GENKO_FARBE = "#008000"
    GENKO_PAPIER = {"A3": (297, 420), "A4": (210, 297), "A5": (148, 210), "SuperB": (330, 483), "C3": (324, 458), "C4": (229, 324),
                    "C5": (162, 229), "Letter": (215.9, 279.4)}

    # Zeilennummern wie in der Vorlage: Neubeginn (Schlüssel von ``zeilennummern_neu``, Name in der Klappe, Beschriftung mit Kürzel im Fenster
    # „Zeilennummer-Optionen“ in dessen Reihenfolge) und die Grenzen der Felder dort (Beginnen mit, Zählintervall, Abstand zum Text in Millimetern)
    ZEILENNUMMERN_ARTEN = (("", "Fortlaufend"), ("seite", "Jede Seite neu beginnen"), ("abschnitt", "Jeden Abschnitt neu beginnen"))
    ZEILENNUMMERN_FENSTERARTEN = (("seite", "Jede &Seite neu beginnen"), ("abschnitt", "Jeden Abschn&itt neu beginnen"), ("", "&Fortlaufend"))
    ZEILENNUMMERN_GRENZEN = {"start": 32767, "intervall": 100, "abstand_mm": 100.0}

    # Klappe „Umbrüche“ im Seitenlayout, beschriftet wie in der Vorlage: Seite, Spalte, Textfluss, dann die vier Abschnittsumbrüche
    UMBRUECHE_TEXTE = ("Seitenumbruch(&P)", "Spaltenumbru&ch", "&Textflussumbruch", "Absch&nittsumbruch auf nächster Seite",
                       "F&ortlaufenden Abschnittsumbruch", "Abschnittsumbruch (&gerade Seite)", "Abschnittsumbruch auf ungera&der Seite")

    # (Beschriftung, Abstand vor, Abstand nach) in Punkt
    ABSATZABSTAND = [("Standard (0 / 0 pt)", 0, 0), ("Kompakt (0 / 4 pt)", 0, 4), ("Locker (0 / 10 pt)", 0, 10),
                     ("Luftig (6 / 12 pt)", 6, 12), ("Vor und nach 12 pt", 12, 12)]
