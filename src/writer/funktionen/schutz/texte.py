"""Texte des Fensters „Bearbeitung einschränken“ und seiner Dialoge."""
from __future__ import annotations

TITEL = "Bearbeitung einschränken"

GRUPPE_FORMATE = "1. Formatierungseinschränkungen"
FORMATE = "Formatierungen auf eine Auswahl von Formatvorlagen beschränken"
EINSTELLUNGEN = "Einstellungen …"

GRUPPE_BEARBEITUNG = "2. Bearbeitungseinschränkungen"
EINSTELLEN = "Dokumentschutz einstellen"
ARTEN = (("lesen", "Schreibgeschützt"), ("aenderungen", "Nachverfolgte Änderungen"), ("kommentare", "Kommentare"),
         ("formulare", "Ausfüllen von Formularen"))
MIT_AUSNAHMEN = ("lesen", "kommentare")
AUSNAHMEN = ("Ausnahmen (optional): Absätze markieren und für jeden zum Bearbeiten freigeben.")
GRUPPEN = "Gruppen:"
JEDER = "Jeder"
JEDER_MENUE = (("naechster", "Nächsten bearbeitbaren Bereich suchen"), ("alle", "Alle bearbeitbaren Bereiche anzeigen"),
               ("entfernen", "Alle Berechtigungen entfernen"))

GRUPPE_START = "3. Schutz anwenden"
STARTEN = "Schutz starten …"
FORMATE_SPEICHERN = "Beschränkung übernehmen"

ERKLAERUNG = {"lesen": "Dieses Dokument ist schreibgeschützt. Bearbeiten lassen sich nur freigegebene Bereiche.",
              "aenderungen": "Alle Änderungen an diesem Dokument werden nachverfolgt. Annehmen und Ablehnen sind gesperrt.",
              "kommentare": "In diesem Dokument sind nur Kommentare und Änderungen in freigegebenen Bereichen erlaubt.",
              "formulare": "In diesem Dokument lassen sich nur Formularfelder ausfüllen."}
FORMATE_AKTIV = "Die Formatierung ist auf ausgewählte Formatvorlagen beschränkt."
NAECHSTER = "Nächster bearbeitbarer Bereich"
ALLE_ZEIGEN = "Alle bearbeitbaren Bereiche anzeigen"
HERVORHEBEN = "Bearbeitbare Bereiche hervorheben"
DEAKTIVIEREN = "Dokumentschutz deaktivieren"
KEINE_BEREICHE = "Es gibt keine bearbeitbaren Bereiche."
BEREICH_LISTE = "Bearbeitbare Bereiche"
STATUS = "Die Bearbeitung ist eingeschränkt."
BEENDET = "Dokumentschutz beendet."

KENNWORT_TITEL = "Sicherungskennwort"
KENNWORT_NEU = "Kennwort (optional):"
KENNWORT_NOCHMAL = "Kennwort bestätigen:"
KENNWORT_HINWEIS = "Ohne Kennwort kann jeder den Schutz wieder aufheben."
KENNWORT_UNGLEICH = "Die beiden Kennwörter stimmen nicht überein."
KENNWORT_EINGEBEN = "Kennwort zum Aufheben des Schutzes:"

VORLAGEN_TITEL = "Formatierungseinschränkungen"
EINBLENDEN = "Einblenden:"
FILTER = (("verwendet", "Verwendete in diesem Dokument"), ("integriert", "Integrierte"), ("eigene", "Benutzerdefinierte"), ("alle", "Alle"))
ZULAESSIG = "Zulässige Formatvorlagen"
GESPERRT = "Einschränkungen"
GRENZWERT = "Grenzwert >"
ALLE_BEGRENZEN = "Alle begrenzen >>"
ZULASSEN = "< Zulassen"
ALLE_ZULASSEN = "<< Alle zulassen"


def bereich_zeile(vorschau: str, absaetze: int) -> str:
    """Anzeigezeile eines freien Bereichs mit Vorschau und Absatzzahl."""
    return f"{vorschau}  ({absaetze} Absatz)" if absaetze == 1 else f"{vorschau}  ({absaetze} Absätze)"


def gefiltert(vorlagen, schluessel: str) -> list:
    """Die Vorlagen, die der Filter „Einblenden“ zeigt."""
    pruefung = {"verwendet": lambda v: v.verwendet, "integriert": lambda v: v.integriert, "eigene": lambda v: not v.integriert}.get(schluessel)
    return [v for v in vorlagen if pruefung is None or pruefung(v)]
