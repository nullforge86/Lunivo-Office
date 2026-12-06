"""Kopf- und Fußzeile auf dem Blatt bearbeiten; Notenfeld.

Tür des Pakets: Aufrufer außerhalb importieren ``KopfFussBearbeiter`` von hier."""
from __future__ import annotations

from .kopffuss_bearbeiter import KopfFussBearbeiter
from .noten_feld import NotenFeld

__all__ = ["KopfFussBearbeiter", "NotenFeld"]
