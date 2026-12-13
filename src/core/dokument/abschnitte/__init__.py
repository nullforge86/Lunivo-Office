"""Tür des Pakets ``core.dokument.abschnitte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .seite import HeaderFooter, PAPER_MM, PageSettings, TEXTRICHTUNGEN, ZEILENNUMMERN_NEU

__all__ = ["HeaderFooter", "PAPER_MM", "PageSettings", "TEXTRICHTUNGEN", "ZEILENNUMMERN_NEU"]
