"""Tür des Pakets ``framework.ki.suche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokument_abschnitte import lesen
from .dokumentensuche import (
    DOKUMENTENSUCHE_VORGABE, ENDUNGEN, Index, MAX_DATEIEN, MAX_DATEI_BYTES, MAX_TERME, STOPP, dateien_in, frage_zu_fts, fundstelle, fundstellen_als_text,
    fundstellen_zeilen,
)
from .suchdienst import MAX_ANTWORT, PROTOKOLL, WERKZEUGE, aufrufen, behandle, main, DATEI as suchdienst_datei
from .websuche import ANBIETER, WEBSUCHE_VORGABE, suche, webtreffer_als_text
from .abschnitte import MAX_ABSCHNITT, MIN_ABSCHNITT, abschnitte_bilden

__all__ = ["ANBIETER", "DOKUMENTENSUCHE_VORGABE", "ENDUNGEN", "Index", "MAX_ABSCHNITT", "MAX_ANTWORT", "MAX_DATEIEN", "MAX_DATEI_BYTES", "MAX_TERME",
           "MIN_ABSCHNITT", "PROTOKOLL", "STOPP", "WEBSUCHE_VORGABE", "WERKZEUGE", "abschnitte_bilden", "aufrufen", "behandle", "dateien_in", "frage_zu_fts",
           "fundstelle", "fundstellen_als_text", "fundstellen_zeilen", "lesen", "main", "suchdienst_datei", "suche", "webtreffer_als_text"]
