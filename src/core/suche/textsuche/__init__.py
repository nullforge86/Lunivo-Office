"""Tür des Pakets ``core.suche.textsuche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .suche import (ABSATZ, ABSCHNITT, END, FELD, FUSS, GRAFIK, GRENZE, MARKEN, SEITE, SPALTE, SPEZIAL, SPEZIAL_ERSETZEN, SuchTeil, Suchauftrag, ZEILE,
    ersatz_text, gueltig, muster, naechster, offset_zu_position, position_zu_offset, roh_text, treffer)

__all__ = ["ABSATZ", "ABSCHNITT", "END", "FELD", "FUSS", "GRAFIK", "GRENZE", "MARKEN", "SEITE", "SPALTE", "SPEZIAL", "SPEZIAL_ERSETZEN", "SuchTeil",
           "Suchauftrag", "ZEILE", "ersatz_text", "gueltig", "muster", "naechster", "offset_zu_position", "position_zu_offset", "roh_text", "treffer"]
