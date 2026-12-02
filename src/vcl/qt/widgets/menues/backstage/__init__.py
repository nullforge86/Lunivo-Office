"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Backstage": ("backstage", "Backstage"),
    "BackstageBaustein": ("backstage_steuerung", "BackstageBaustein"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "backstage":
        from . import backstage as _datei
    elif datei == "backstage_steuerung":
        from . import backstage_steuerung as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
