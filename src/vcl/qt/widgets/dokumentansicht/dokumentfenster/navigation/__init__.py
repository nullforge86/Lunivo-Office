"""Tür des Pakets ``vcl.qt.widgets.dokumentansicht.dokumentfenster.navigation``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .werte import TITEL
from .suche import NavigationSuche
from .kommentare import NavigationKommentare
from .ueberschriften import NavigationUeberschriften
from .aenderungen import NavigationAenderungen

__all__ = ["NavigationAenderungen", "NavigationKommentare", "NavigationSuche", "NavigationUeberschriften", "TITEL"]
