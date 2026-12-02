"""Qt-freie Teile des Reiters „Einfügen“: feste Werte.

Tür des Pakets: Aufrufer außerhalb importieren ``EinfuegenWerte`` von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "EinfuegenWerte": ("werte", "EinfuegenWerte"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "werte":
        from . import werte as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
