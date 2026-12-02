"""Tür des Pakets ``core.diagramme.typen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .kartesisch import FEHLER_ANTEIL, TABELLE_ZEILE, dataclasses_ersetzen, kartesisch_zeichnen, trend
from .kreisdiagramm import kreis_zeichnen
from .kursdiagramm import kurs_zeichnen
from .netzdiagramm import netz_zeichnen

__all__ = ["FEHLER_ANTEIL", "TABELLE_ZEILE", "dataclasses_ersetzen", "kartesisch_zeichnen", "kreis_zeichnen", "kurs_zeichnen", "netz_zeichnen", "trend"]
