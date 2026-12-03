"""Tür des Pakets ``writer.objektwerkzeuge.diagramme``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .diagrammformat import diagramm_pfeil_groessen, diagramm_pfeile, diagramm_strichtypen, diagramm_vertikal_ausrichtungen, strich_schluessel

__all__ = ["diagramm_pfeil_groessen", "diagramm_pfeile", "diagramm_strichtypen", "diagramm_vertikal_ausrichtungen", "strich_schluessel"]
