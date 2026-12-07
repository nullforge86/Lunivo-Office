"""Zustand des Themas, den auch Bausteine unterhalb des Themas lesen (zum Beispiel die Symbole): ob das Thema „Mint“ aktiv ist."""
from __future__ import annotations

_MINT = False                                                      # Thema „Mint“ aktiv (gesetzt von ``thema.apply_theme``)


def mint_aktiv() -> bool:
    """Wahr, wenn das Mint-Farbschema aktiv ist."""
    return _MINT


def mint_setzen(wert: bool) -> None:
    """Mint-Farbschema ein- oder ausschalten."""
    global _MINT
    _MINT = bool(wert)
