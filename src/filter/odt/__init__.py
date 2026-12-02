"""Tür des Pakets ``filter.odt``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "lese_odt_dokument": ("odt_dokument_leser", "lese_odt_dokument"),
    "odt_modell_daten": ("odt_modell_schreiber", "odt_modell_daten"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "odt_modell_schreiber":
        from . import odt_modell_schreiber as _datei
    elif datei == "odt_dokument_leser":
        from . import odt_dokument_leser as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
