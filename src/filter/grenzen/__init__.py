"""Tür des Pakets ``filter.grenzen``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "GRENZEN": ("import_grenzen", "GRENZEN"),
    "Grenzen": ("import_grenzen", "Grenzen"),
    "MB": ("import_grenzen", "MB"),
    "lxml_parser": ("import_grenzen", "lxml_parser"),
    "pruefe_dateigroesse": ("import_grenzen", "pruefe_dateigroesse"),
    "pruefe_paket": ("import_grenzen", "pruefe_paket"),
    "sicheres_xml": ("import_grenzen", "sicheres_xml"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "import_grenzen":
        from . import import_grenzen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
