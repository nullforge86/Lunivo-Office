"""Tür des Pakets ``core.dokument.abschnitte.deckblatt``: Vorlagen für Deckblätter, gebaut aus freien Textobjekten. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .deckblatt_vorlagen import (ARBEIT, ARTIKEL, FIRMA, Feld, GESTALTUNGEN, Gestaltung, LEBENSLAUF, NAMEN, SERIF, entfernen, gestaltung, grafik,
    hat_deckblatt, textfelder, zeichnen_mit)

__all__ = ["ARBEIT", "ARTIKEL", "FIRMA", "Feld", "GESTALTUNGEN", "Gestaltung", "LEBENSLAUF", "NAMEN", "SERIF", "entfernen", "gestaltung", "grafik",
           "hat_deckblatt", "textfelder", "zeichnen_mit"]
