"""Feste Texte und Werte der Funktion „Umschläge“ (Qt-frei)."""
from __future__ import annotations

TITEL = "Umschläge"
OPTIONEN_TITEL = "Umschlagoptionen"
HINWEIS_DRUCKFACH = "Vor dem Drucken Umschläge in folgendes Druckfach einlegen."
HINWEIS_EINZUG = "Passen Sie den Umschlageinzug an Ihren Drucker an. „Zurücksetzen“ stellt die Standardeinstellungen wieder her."

STANDARD_FORMAT = "DIN lang (220 × 110 mm)"
# Zufuhrmethoden: Lage des Umschlags im Einzug, als Anteil des freien Platzes quer zur Einzugsrichtung
ZUFUHR = (("Links anlegen", 0.0), ("Mittig anlegen", 0.5), ("Rechts anlegen", 1.0))
STANDARD_ZUFUHR = 2
EINZUG_BREITE_MM = 210.0                       # Breite des Papiereinzugs

# Felder „Von links“ / „Von oben“ in Zentimetern; der kleinste Wert steht für „Automatisch“
AUTOMATISCH = "Automatisch"
LAGE_AUTOMATISCH_CM = -0.1
LAGE_HOECHSTENS_CM = 35.0
LAGE_SCHRITT_CM = 0.1
LAGE_STELLEN = 1
LAGE_EINHEIT = " cm"
MM_JE_CM = 10.0
