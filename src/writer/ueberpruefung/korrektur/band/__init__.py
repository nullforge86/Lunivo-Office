"""Tür des Pakets ``writer.ueberpruefung.korrektur.band``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Funktion": ("schreibhilfe_katalog", "Funktion"),
    "REITER": ("schreibhilfe_katalog", "REITER"),
    "VORLESEN": ("schreibhilfe_katalog", "VORLESEN"),
    "fuer_gruppe": ("schreibhilfe_katalog", "fuer_gruppe"),
    "fuer_reiter": ("schreibhilfe_katalog", "fuer_reiter"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "schreibhilfe_katalog":
        from . import schreibhilfe_katalog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
