"""Tür des Pakets ``core.formatvorlagen.seiten``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .geruest_vorlagen import geruest_schreiben, vorlagen_muster, vorlagen_rubriken, vorlagenordner
from .deckblatt_vorlagen import (ARBEIT, ARTIKEL, FIRMA, Feld, GESTALTUNGEN, Gestaltung, LEBENSLAUF, NAMEN, SERIF, entfernen, gestaltung, grafik,
    hat_deckblatt, textfelder, zeichnen_mit)

__all__ = ["geruest_schreiben", "vorlagen_muster", "vorlagen_rubriken", "vorlagenordner", "ARBEIT", "ARTIKEL", "FIRMA", "Feld", "GESTALTUNGEN",
           "Gestaltung", "LEBENSLAUF", "NAMEN", "SERIF", "entfernen", "gestaltung", "grafik", "hat_deckblatt", "textfelder", "zeichnen_mit"]
