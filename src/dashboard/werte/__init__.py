"""Tür des Pakets ``dashboard.werte``. Aufrufer außerhalb des Pakets importieren nur von hier.

Neutrale, unveränderliche Übergabewerte des Dashboards."""
from __future__ import annotations

from .dokumente import Angaben, Dokumenteintrag, Eintrag, Neuknopf, Reiter

__all__ = ["Angaben", "Dokumenteintrag", "Eintrag", "Neuknopf", "Reiter"]
