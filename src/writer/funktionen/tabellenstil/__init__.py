"""Tür des Pakets ``writer.funktionen.tabellenstil`` (Qt-frei): Rahmenstift und Rahmenwahl."""
from __future__ import annotations

from .rahmenwahl import alle_seiten, seiten
from .stift import OHNE_LINIE, Stift, breiten, breitentext, neuer_stift

__all__ = ["alle_seiten", "seiten", "OHNE_LINIE", "Stift", "breiten", "breitentext", "neuer_stift"]
