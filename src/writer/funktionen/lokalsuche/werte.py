"""Texte, Grenzen und Filter der Suche „In Dateien“ (linkes Feld „Suchen und ersetzen“)."""
from __future__ import annotations

ANZAHL_TREFFER = 30
ANZAHL_VOR_FILTER = 500                 # so viele Abschnitte werden geholt, wenn Dateityp oder Zeitraum nachträglich aussieben
AUSZUG_ZEICHEN = 160
MINDESTLAENGE = 3

DATEITYPEN = (("DOCX", (".docx",)), ("ODT", (".odt",)), ("RTF", (".rtf",)), ("TXT", (".txt",)), ("PDF", (".pdf",)))

REITER = "In Dateien"
PLATZHALTER = "Titel oder Text in Dateien suchen"
OHNE_ORDNER = "Bitte zuerst einen Suchordner auswählen."
LEER = "Die Suchzeichenfolge darf nicht leer sein."
ZU_KURZ = "Bitte einen Suchbegriff mit mindestens drei Zeichen eingeben."
OHNE_TYP = "Bitte mindestens einen Dateityp ankreuzen."
ZEITRAUM_VERKEHRT = "Der Beginn des Zeitraums liegt nach dem Ende."
LAEUFT = "Die Dokumente werden gelesen und durchsucht …"
NICHTS = "Nichts gefunden."
FEHLER = "Die Suche hat nicht geklappt: {}"

SUCHEN = "Suchen"
FELD = "Suchbegriff"
SUCHORDNER = "Suchordner:"
ORDNER_WAEHLEN = "Klicken, um Ordner auszuwählen"
ZEIT = "Aktualisierungszeit:"
STARTZEIT = "Startzeit"
ENDZEIT = "Endzeit"
ZEIT_PFEIL = "→"
TYPEN = "Dateityp:"
ALLE_TYPEN = "Alle Typen"
KEIN_TYP = "Kein Typ"
ZURUECKSETZEN = "Zurücksetzen"
LEERE_ANSICHT = "Schnelles Auffinden lokaler Dokumente"
LEERE_ANSICHT_ZUSATZ = "Unterstützung bei der Suche nach Titel und Text"
FUNDSTELLEN = "Fundstellen"
