"""Tür des Pakets ``core.layout.drucklayout.ausgabe.tabelle``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .tabellenrenderer import zeichne_textrahmen, zeichne_zelle

__all__ = ["zeichne_textrahmen", "zeichne_zelle"]
