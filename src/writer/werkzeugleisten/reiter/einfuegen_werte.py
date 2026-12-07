"""Feste Werte des Reiters „Einfügen“ (Qt-frei): Dateitypen, Wasserzeichen-Vorgaben, Symbole, Seitenzahl-AutoTexte und die Schlüssel
der zugehörigen Einstellungen."""
from __future__ import annotations


class EinfuegenWerte:
    # Dateitypen im Fenster „Dateiobjekt einfügen“ ohne die Bilder (deren Muster kommt aus dem Baukasten)
    """Feste Werte des Reiters Einfügen, etwa Dateitypen."""
    DATEIOBJEKT_TYPEN_OHNE_BILDER = [("Alle Dateien", "*"), ("Dokumente", "*.docx *.doc *.odt *.rtf *.txt *.md"),
                                     ("Tabellen", "*.xlsx *.xls *.ods *.csv"), ("Präsentationen", "*.pptx *.ppt *.odp"), ("PDF", "*.pdf")]

    # Wasserzeichen-Galerie: (Text, Winkel)
    WASSERZEICHEN_VORGABEN = (("VERTRAULICH", -45), ("NICHT KOPIEREN", -45), ("ORIGINAL", 0), ("BEISPIEL", 0), ("STRENG GEHEIM", -45),
                              ("EILT", 0))
    EIGENE_WASSERZEICHEN = "einfuegen/wasserzeichen_eigene"
    EIGENE_ANZAHL = 6

    # Symbol-Klappe
    BENUTZER_SYMBOLE = ("—", "+", "-", "×", "÷", "kg", "mm", "cm", "m²", "α", "g", "β", "θ", "℃", "〖", "{", "©", "®", "@", "&", "*", "#",
                        "%", "‰", "$", "¥", "§", "¦", "※", "◎", "≈", "…", "≤", "≥", "≦", "≧")
    ZULETZT_SYMBOLE = "einfuegen/symbole_zuletzt"
    ZULETZT_ANZAHL = 24

    # Seitenzahl-AutoTexte der Vorlage: (Name, [Text oder (Feldanweisung)])
    AUTOTEXTE_SEITE = [("- Seite -", ["- ", ("PAGE",), " -"]), ("Seite X", ["Seite ", ("PAGE",)]),
                       ("Gesamtmenge von Y Seite", ["Gesamt ", ("NUMPAGES",), " Seiten"]),
                       ("Seite X von Y", ["Seite ", ("PAGE",), " von ", ("NUMPAGES",)])]
