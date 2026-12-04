"""Tür des Pakets ``framework.dokumentverwaltung.kerndienste``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .kernorte import anmelden
from .vektor_bilder import ist_emf, ist_wmf, masse_px, metafile_rgba

__all__ = ["anmelden", "ist_emf", "ist_wmf", "masse_px", "metafile_rgba"]
