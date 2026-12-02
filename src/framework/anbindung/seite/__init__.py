"""Tür des Pakets ``framework.anbindung.seite``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anbindung import Seitenmasse, inhalt_px, paper_mm, papier_name, standardmasse

__all__ = ["Seitenmasse", "inhalt_px", "paper_mm", "papier_name", "standardmasse"]
