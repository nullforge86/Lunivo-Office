"""Tür des Pakets ``framework.ki.konfiguration``: die KI-Konfiguration und die daraus gebauten Anweisungen (Prompt-Vorlagen). Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .ki_anweisungen import (ANWEISUNG_ANALYSE, ANWEISUNG_ZUSAMMENFASSUNG, NUR_ZEILEN, anweisung_korrektur, anweisung_text_aktion, anweisung_uebersetzung,
    anweisung_vorschlaege, steckbrief, zettel)
from .ki_konfiguration import (AKTIONS_MODI, AKTION_SATZ, ANBIETER_TAGS, ANBIETER_VORLAGEN, ARGOS_MARKE, ASSISTENT_ARTEN, ASSISTENT_AUSLOESER,
    ASSISTENT_UMFAENGE, AUFGABEN, AUTO_MARKE, CHAT_VORGABE, CLAUDE_URL, EIGEN_MARKE, EMPFAENGER, FORTLAUFEND_MODI, KIKonfig, KOMMENTAR_NUR, KOMMENTAR_ZUSATZ,
    LERN_SCHWELLE, MODELLE_FEST, OLLAMA_MARKE, OLLAMA_URL, PREISE, SPRACHEN, TEXT_AKTIONEN, UMFAENGE, VORLAGEN_ASSISTENT, VORLAGE_ANWEISUNG, VORSCHLAG_BAUPLAN,
    ZETTEL_GRENZE, assistent_normiert, ist_lokale_url)
from .assistent_lauf import (BEGRUENDUNG_TRENNER, Drossel, HOECHSTZAHL_STUNDE, MAX_ZEICHEN, MINDESTABSTAND, MIN_ZEICHEN, VERZOEGERUNG_MAX, VERZOEGERUNG_MIN,
    VERZOEGERUNG_VORGABE, absatz_geaendert, eingabe_kuerzen, ergebnis_wirkt, trenne_begruendung, verzoegerung_begrenzen)

__all__ = ["AKTIONS_MODI", "AKTION_SATZ", "ANBIETER_TAGS", "ANBIETER_VORLAGEN", "ANWEISUNG_ANALYSE", "ANWEISUNG_ZUSAMMENFASSUNG", "ARGOS_MARKE",
           "ASSISTENT_ARTEN", "ASSISTENT_AUSLOESER", "ASSISTENT_UMFAENGE", "AUFGABEN", "AUTO_MARKE", "CHAT_VORGABE", "CLAUDE_URL", "EIGEN_MARKE",
           "EMPFAENGER", "FORTLAUFEND_MODI", "KIKonfig", "KOMMENTAR_NUR", "KOMMENTAR_ZUSATZ", "LERN_SCHWELLE", "MODELLE_FEST", "NUR_ZEILEN",
           "OLLAMA_MARKE", "OLLAMA_URL", "PREISE", "SPRACHEN", "TEXT_AKTIONEN", "UMFAENGE", "VORLAGEN_ASSISTENT", "VORLAGE_ANWEISUNG",
           "VORSCHLAG_BAUPLAN", "ZETTEL_GRENZE", "anweisung_korrektur", "anweisung_text_aktion", "anweisung_uebersetzung", "anweisung_vorschlaege",
           "assistent_normiert", "ist_lokale_url", "steckbrief", "zettel", "BEGRUENDUNG_TRENNER", "Drossel", "HOECHSTZAHL_STUNDE", "MAX_ZEICHEN",
           "MINDESTABSTAND", "MIN_ZEICHEN", "VERZOEGERUNG_MAX", "VERZOEGERUNG_MIN", "VERZOEGERUNG_VORGABE", "absatz_geaendert", "eingabe_kuerzen",
           "ergebnis_wirkt", "trenne_begruendung", "verzoegerung_begrenzen"]
