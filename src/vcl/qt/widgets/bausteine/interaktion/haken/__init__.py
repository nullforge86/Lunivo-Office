"""Haken und Auswahlknopf als Bausteine aus Form, Inhalt und Verhalten."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "haken_haken": ("haken", "haken"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "haken":
        from . import haken as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
