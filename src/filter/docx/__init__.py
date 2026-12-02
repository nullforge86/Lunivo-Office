"""Tür des Pakets ``filter.docx``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "_GEOMETRIE": ("docx_formen", "_GEOMETRIE"),
    "_GEOMETRIE_UMGEKEHRT": ("docx_formen", "_GEOMETRIE_UMGEKEHRT"),
    "docx_dokument_daten": ("docx_modell_schreiber", "docx_dokument_daten"),
    "lese_docx_dokument": ("docx_dokument_leser", "lese_docx_dokument"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "docx_modell_schreiber":
        from . import docx_modell_schreiber as _datei
    elif datei == "docx_dokument_leser":
        from . import docx_dokument_leser as _datei
    elif datei == "docx_formen":
        from . import docx_formen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
