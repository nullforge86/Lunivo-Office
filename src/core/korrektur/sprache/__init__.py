"""Tür des Pakets ``core.korrektur.sprache``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .klang import vorschlaege_fuer
from .klangpruefung import klang_fund_wort, pruefe_klang
from .phonetik import de_schluessel, gleicher_anfang, ist_teilfolge
from .nachbarn import ABC, nachbar_woerter

__all__ = ["ABC", "de_schluessel", "gleicher_anfang", "ist_teilfolge", "klang_fund_wort", "nachbar_woerter", "pruefe_klang", "vorschlaege_fuer"]
