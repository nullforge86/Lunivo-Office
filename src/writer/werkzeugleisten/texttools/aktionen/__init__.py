"""Qt-freie Teile des Kontext-Reiters „Texttools“: Zustände und feste Werte.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "FORMSTIL_KACHELN": ("werte", "FORMSTIL_KACHELN"),
    "STRICHE": ("werte", "STRICHE"),
    "TextToolsZustaende": ("zustaende", "TextToolsZustaende"),
    "WA_STILKACHELN": ("werte", "WA_STILKACHELN"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "werte":
        from . import werte as _datei
    elif datei == "zustaende":
        from . import zustaende as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
