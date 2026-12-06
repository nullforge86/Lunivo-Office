"""Aktionen und Klappen des Kontext-Reiters „Texttools“, je Funktionsgruppe eine Datei.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier.
"""
from __future__ import annotations

from .absatz import TextToolsAbsatz
from .anschluss import TextToolsAnschluss
from .form import TextToolsForm
from .navigation import TextToolsNavigation
from .schrift import TextToolsSchrift
from .stile import TextToolsStile
from .verknuepfung import TextToolsVerknuepfung
from .band_befehle import TextToolsBandBefehle

__all__ = ["TextToolsAbsatz", "TextToolsAnschluss", "TextToolsForm", "TextToolsNavigation", "TextToolsSchrift", "TextToolsStile", "TextToolsVerknuepfung",
           "TextToolsBandBefehle"]
