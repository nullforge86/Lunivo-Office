"""Beschriftungen und Hinweise der Bearbeitung von Kopf- und Fußzeile auf dem Blatt – die eine Stelle für diese Texte."""
from __future__ import annotations

ZONEN = ("kopf", "fuss")
ZONE_VORGABE = "kopf"
ZONENNAMEN = {"kopf": "Kopfzeile", "fuss": "Fußzeile"}
ZUSATZ_GERADE = "gerader Seiten"
ZUSATZ_UNGERADE = "ungerader Seiten"
KENNUNG_GERADE = "even_"                      # so beginnt der Feldname der Zeile für gerade Seiten

PANEL_FORMAT = "Format"
PANEL_POSITION = "Position:"
PANEL_BEREICH = "Übernehmen für:"
PANEL_OK = "OK"
NUMMERIERUNG = "Seitennummerierung"
NUMMERIERUNG_FORTSETZEN = "Nummerierung fortsetzen"

HINWEIS_DOPPELKLICK = "Doppelklick bearbeitet die {name}"     # Hinweis beim Überfahren des Kopf- bzw. Fußbereichs
HINWEIS_NICHT_DARSTELLBAR = "Das lässt sich nur für die erste Seite oder einen ganzen Abschnitt einstellen."
HINWEIS_KEINE_SEITENZAHL = "Hier steht keine Seitenzahl."
HINWEIS_DATUM_FEST = "In der Kopf- und Fußzeile steht das Datum als fester Text."

# Fenster „Kopf- und Fußzeile“ (Optionen)
OPTIONEN_TITEL = "Kopf- und Fußzeile"
OPTIONEN_SEITEN = "Unterschiedliche Seiteneinstellungen"
OPTIONEN_ERSTE = "Erste Seite anders"
OPTIONEN_GERADE = "Gerade und ungerade Seiten untersch."
OPTIONEN_ANZEIGEN = "Kopfzeile anzeigen"
OPTIONEN_LINIE_UNGERADE = "Kopfzeilenlinie auf ungeraden Seiten anzeigen"
OPTIONEN_LINIE_GERADE = "Kopfzeilenlinie auf geraden Seiten anzeigen"
OPTIONEN_LINIE_ERSTE = "Kopfzeilenlinie auf erster Seite anzeigen"
OPTIONEN_VORHERIGE = "Kopf- oder Fußzeile wie Vorherige"
OPTIONEN_KOPF_VERKNUEPFT = "Kopfzeile verknüpft mit vorheriger"
OPTIONEN_FUSS_VERKNUEPFT = "Fußzeile verknüpft mit vorheriger"
OPTIONEN_SEITENZAHL = "Seitenzahl"
OPTIONEN_SEITENZAHL_KEINE = "Keine"
OPTIONEN_LAGEN = (("left", "Links"), ("center", "Mitte"), ("right", "Rechts"), ("innen", "Innen"), ("aussen", "Außen"))   # Eintrag: „Kopfzeile-Links“
OPTIONEN_EINRICHTEN = "Seite einrichten …"
OPTIONEN_ABBRECHEN = "Abbrechen"
OPTIONEN_BESTAETIGEN = "Bestätigen"

# Fenster „Ausrichtungstabstopp“
TABSTOPP_TITEL = "Ausrichtungstabstopp"
TABSTOPP_AUSRICHTUNG = "Ausrichtung"
TABSTOPP_AUSRICHTUNGEN = (("left", "&Links"), ("center", "&Zentriert"), ("right", "Re&chts"))
TABSTOPP_VORGABE = "center"
TABSTOPP_BEZUG = "Ausrichten relativ zu:"
TABSTOPP_BEZUEGE = (("margin", "Seitenrand"), ("indent", "Einzug"))
TABSTOPP_FUELLUNG = "Füllzeichen"
TABSTOPP_FUELLUNG_SPALTEN = 3
TABSTOPP_FUELLUNG_VORGABE = "none"

FELD_SEITE = "PAGE"                           # Feld im Text der Zeile: die Nummer der Seite
FELD_SEITEN = "PAGES"                         # Feld im Text der Zeile: die Anzahl der Seiten
MARKE_SEITENZAHL = "{" + FELD_SEITE           # so beginnt ein Seitenzahl-Feld im Text ({PAGE} und {PAGES})
TABULATOR = "\t"


def etikett(zone: str, gerade_ungerade: bool, feldname: str) -> str:
    """Das Etikett am Bereich: „Kopfzeile“ / „Fußzeile“, bei „Gerade und ungerade Seiten unterschiedlich“ mit dem Zusatz, für welche Seiten."""
    name = ZONENNAMEN[zone]
    if gerade_ungerade:
        return name + " " + (ZUSATZ_GERADE if feldname.startswith(KENNUNG_GERADE) else ZUSATZ_UNGERADE)
    return name
