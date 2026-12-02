"""Vorlagenbausteine."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AufklappBereich": ("vorlagen_chips", "AufklappBereich"),
    "FormatvorlagenBereich": ("formatvorlagen_bereich", "FormatvorlagenBereich"),
    "VorlagenChips": ("vorlagen_chips", "VorlagenChips"),
    "VorlagenGalerie": ("vorlagen_galerie", "VorlagenGalerie"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "formatvorlagen_bereich":
        from . import formatvorlagen_bereich as _datei
    elif datei == "vorlagen_chips":
        from . import vorlagen_chips as _datei
    elif datei == "vorlagen_galerie":
        from . import vorlagen_galerie as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
