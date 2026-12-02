"""Zusammensetzung des Seitenhintergrunds für das Band.

Tür des Pakets: Aufrufer außerhalb importieren ``SeitenhintergrundBandBefehle`` von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "SeitenhintergrundBandBefehle": ("band_befehle", "SeitenhintergrundBandBefehle"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "band_befehle":
        from . import band_befehle as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
