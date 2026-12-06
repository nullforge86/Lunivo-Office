"""Die Einträge der Klappen an den Knöpfen auf dem Blatt (Kopf- und Fußzeile) als Daten: (Schlüssel, Beschriftung).

Die Oberfläche zeigt sie nur an und meldet den gewählten Schlüssel an den Bearbeiter; welche Schlüssel es gibt, steht allein hier."""
from __future__ import annotations

# „Seitenzahl löschen“: wo die Seitenzahl entfernt wird
LOESCHEN = (("aktuelle", "Aktuelle Seite"), ("dokument", "Gesamtes Dokument"), ("auf", "Auf aktuelle Seite"), ("von", "Von aktueller Seite"),
            ("abschnitt", "Aktueller Abschnitt"))

def format_vorwahl(formate: list[tuple[str, str]], text: str, zahlenart: str) -> int:
    """Stelle des Eintrags in ``formate`` (Muster, Zahlenart), den die Zeile ``text`` mit ``zahlenart`` trägt: das längste passende Muster; sonst der erste."""
    passend = [i for i, (muster, zahl) in enumerate(formate) if zahl == zahlenart and muster in text]
    return max(passend, key=lambda i: len(formate[i][0]), default=0)


# Galerie „Seitenzahl ▾“: Beschriftungen der Vorlage
GALERIE_KEINE = "Keine Seitenzahl"
GALERIE_ABSCHNITTE = {"kopf": "Kopfzeile", "fuss": "Fußzeile"}
GALERIE_EINFUEGEN = "Seitenzahl einfügen …"
GALERIE_AN_MARKE = "Seitennummer an aktueller Position einfügen"
GALERIE_LOESCHEN = "Seitenzählung löschen"

# Menü „Kopfzeilen ▾“: Linie unter der Kopfzeile und ihre Farbe
LINIE_KEINE = "Keine Linie"
LINIE_FARBE = "Kopfzeilenfarbe"
LINIE_FARBE_AUTO = "Automatisch"
LINIE_FARBE_MEHR = "Mehr Farben"

# „Seitenzahl einfügen“: Position als Kacheln, je Tupel eine Reihe
POSITIONEN = ((("left", "Links"), ("center", "Zentriert"), ("right", "Rechts")), (("aussen", "Außen"), ("innen", "Innen")))
POSITION_VORGABE = "center"

# „Seitenzahl einfügen“: wofür die Seitenzahl übernommen wird
BEREICHE = (("dokument", "Gesamtes Dokument"), ("seite", "Von aktueller Seite"), ("abschnitt", "Aktueller Abschnitt"))
BEREICH_VORGABE = "dokument"

# Absatz-Symbol links vom Feld
ABSATZ = (("zuruecksetzen", "Absatzformat zurücksetzen"), ("ausblenden", "Symbol vom Absatz-Layout ausblenden"))
AUSRICHTUNG_VORGABE = "center"                # „Absatzformat zurücksetzen“ stellt diese Ausrichtung wieder her
