"""Tür des Pakets ``dashboard.funktionen``. Aufrufer außerhalb des Pakets importieren nur von hier.

Teile der einzelnen Funktionen des Dashboards (Aktionen, Zustände, Felder), je Funktion ein eigener Ordner."""
from __future__ import annotations

from .liste import ALLE, art_von, datumstext, filtern, groessentext, gruppieren, sichtbare, sortieren, tagtext

__all__ = ["ALLE", "art_von", "datumstext", "filtern", "groessentext", "gruppieren", "sichtbare", "sortieren", "tagtext"]
