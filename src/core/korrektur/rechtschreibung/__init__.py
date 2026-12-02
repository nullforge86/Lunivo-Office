"""Tür des Pakets ``core.korrektur.rechtschreibung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .autokorrektur import HOCH, SCHALTER, WOCHENTAGE, kleinste_aenderung, korrigiere
from .pruefung import (ABC, ABKUERZUNG, DASS_EIGENSCHAFTEN, DENK_ZEITWOERTER, DENK_ZEITWOERTER_ENG, FOLGT_NEBENSATZ, FUERWOERTER, GRAMMATIK_PRUEFER,
    GRAMMATIK_REGELN, GROSS_REGELN, HINWEIS_PRUEFER, KEIN_HAUPTWORT, KEIN_KOMMA_DAVOR, KOMMA_REGELN, NEBENSATZ_WOERTER, PRUEFER_NAMEN, REGEL_PRUEFER,
    STEIGERUNGEN, WORT_PRUEFER, ZEICHEN_REGELN, ZEITANGABEN, ZEITWOERTER, finde_probleme, gross_dahinter, ist_abkuerzung, ist_korrektur, nachbar_woerter,
    ohne_ueberschneidung, pruefe_tippfehler, pruefe_woerter, pruefer_aktiv, regel, tippfehler_vorschlag, wende_regeln_an)

__all__ = ["ABC", "ABKUERZUNG", "DASS_EIGENSCHAFTEN", "DENK_ZEITWOERTER", "DENK_ZEITWOERTER_ENG", "FOLGT_NEBENSATZ", "FUERWOERTER", "GRAMMATIK_PRUEFER",
           "GRAMMATIK_REGELN", "GROSS_REGELN", "HINWEIS_PRUEFER", "HOCH", "KEIN_HAUPTWORT", "KEIN_KOMMA_DAVOR", "KOMMA_REGELN", "NEBENSATZ_WOERTER",
           "PRUEFER_NAMEN", "REGEL_PRUEFER", "SCHALTER", "STEIGERUNGEN", "WOCHENTAGE", "WORT_PRUEFER", "ZEICHEN_REGELN", "ZEITANGABEN", "ZEITWOERTER",
           "finde_probleme", "gross_dahinter", "ist_abkuerzung", "ist_korrektur", "kleinste_aenderung", "korrigiere", "nachbar_woerter",
           "ohne_ueberschneidung", "pruefe_tippfehler", "pruefe_woerter", "pruefer_aktiv", "regel", "tippfehler_vorschlag", "wende_regeln_an"]
