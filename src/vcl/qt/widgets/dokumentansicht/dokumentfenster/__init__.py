"""Paket."""
from __future__ import annotations

from .dokument_bereich import DocumentTab
from .dokument_reiter import DocTabs
from .navigation_hilfen import SEITEN
from .navigation_panel import NavigationPanel
from .navigation import TITEL

__all__ = ["DocTabs", "DocumentTab", "NavigationPanel", "SEITEN", "TITEL"]
