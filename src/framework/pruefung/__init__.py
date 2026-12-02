"""Schichtensperre: Richtungsregeln, Übergangsliste und Startwächter.

Tür des Pakets ``framework.pruefung``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .ausgangspruefung import pruefe

__all__ = ["pruefe"]
