"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "RegisterBand": ("band_leiste", "RegisterBand"),
    "STANDARD_VERSTECKT": ("band_leiste", "STANDARD_VERSTECKT"),
    "STILE_KATALOG": ("band_leiste", "STILE_KATALOG"),
    "Symbolleisten": ("werkzeugleisten", "Symbolleisten"),
    "lade_register": ("band_leiste", "lade_register"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "band_leiste":
        from . import band_leiste as _datei
    elif datei == "werkzeugleisten":
        from . import werkzeugleisten as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
