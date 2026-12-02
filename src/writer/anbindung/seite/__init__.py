"""Tür des Pakets ``writer.anbindung.seite``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anbindung import inhalt_px, paper_mm, papier_name, standardmasse

__all__ = ["inhalt_px", "paper_mm", "papier_name", "standardmasse"]
