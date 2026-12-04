"""Tür des Pakets ``core.layout.drucklayout.objektlage``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .objekte import objekt_rechteck
from .objektlayout import OBJEKT_ABSTAND, UMBRUCH_MIT_UMFLUSS, objekt_rechteck as freies_objekt_rechteck

__all__ = ["objekt_rechteck", "OBJEKT_ABSTAND", "UMBRUCH_MIT_UMFLUSS", "freies_objekt_rechteck"]
