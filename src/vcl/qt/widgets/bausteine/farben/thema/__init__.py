"""Thema und Stil der Oberfläche.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "_MINT": ("thema", "_MINT"),
    "apply_theme": ("thema", "apply_theme"),
    "karte_einrichten": ("thema", "karte_einrichten"),
    "karten_luft": ("thema", "karten_luft"),
    "kopf_grund": ("thema", "kopf_grund"),
    "kopf_symbolfarbe": ("thema", "kopf_symbolfarbe"),
    "mint_abstaende": ("thema", "mint_abstaende"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "thema":
        from . import thema as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
