"""Tür des Pakets ``writer.anbindung.vorlagenordner``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anbindung import vorlagen_ordner, vorlagen_ordner_pfad

__all__ = ["vorlagen_ordner", "vorlagen_ordner_pfad"]
