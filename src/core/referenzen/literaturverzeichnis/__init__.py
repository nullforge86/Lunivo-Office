"""Tür des Pakets ``core.referenzen.literaturverzeichnis``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .literatur import TYPEN, ZITIERWEISEN, eintrag, literaturverzeichnis
from .quelle_tag import quellen_kurzname
from .zitat import zitat_einfuegen

__all__ = ["TYPEN", "ZITIERWEISEN", "eintrag", "literaturverzeichnis", "quellen_kurzname", "zitat_einfuegen"]
