"""Seitenplan und Platzvergabe der Layout-Schicht (Bereiche, Blattgröße, Ränder, Spalten). Siehe dokumentation/architektur/layout-schicht.md."""

from .seitenplan import gleiche_geometrie, spalten

__all__ = ["gleiche_geometrie", "spalten"]
