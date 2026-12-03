"""Tür des Pakets ``writer.statusleiste``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokumentansichten import ANSICHTSARTEN, Ansichtsart, ZOOMWAHLEN, ZOOM_PROZENT_MAX, ZOOM_PROZENT_MIN, Zoomwahl

__all__ = ["ANSICHTSARTEN", "Ansichtsart", "ZOOMWAHLEN", "ZOOM_PROZENT_MAX", "ZOOM_PROZENT_MIN", "Zoomwahl"]
