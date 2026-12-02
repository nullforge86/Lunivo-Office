"""Eingabefeld als Baustein aus Form, Inhalt und Verhalten."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "zeilenfeld": ("feld", "zeilenfeld"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "feld":
        from . import feld as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
