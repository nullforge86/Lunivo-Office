"""Bedienelemente des Reiters „Tabellenstil“ (Qt-frei): Reiter und Anschluss ans Framework.

Tür des Pakets: Aufrufer außerhalb importieren nur von hier."""
from __future__ import annotations

from .anschluss import (diagonale, diagonalmuster,format_loeschen, linie_malen, option_umschalten, rahmen, stand, stil_anwenden,
    stilangabe, stile, stiloptionen, themenfarbe_setzen, themenfarben, vorschau)
from .kontext_reiter import TABELLENSTIL

__all__ = ["diagonale", "diagonalmuster","format_loeschen", "linie_malen", "option_umschalten", "rahmen", "stand",
           "stil_anwenden", "stilangabe", "stile", "stiloptionen", "themenfarbe_setzen", "themenfarben", "vorschau", "TABELLENSTIL"]
