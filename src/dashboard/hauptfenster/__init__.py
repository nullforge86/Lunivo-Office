"""Tür des Pakets ``dashboard.hauptfenster``. Aufrufer außerhalb des Pakets importieren nur von hier.

Aufbau des Hauptfensters des Dashboards als Beschreibung."""
from __future__ import annotations

from .aufbau import detailknoepfe, navigation, neuknoepfe

__all__ = ["detailknoepfe", "navigation", "neuknoepfe"]
