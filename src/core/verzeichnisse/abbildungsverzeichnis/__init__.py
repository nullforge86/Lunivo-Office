"""Tür des Pakets ``core.verzeichnisse.abbildungsverzeichnis``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "SEQ_FORMAT": ("beschriftung", "SEQ_FORMAT"),
    "beschriftung_einfuegen": ("beschriftung", "beschriftung_einfuegen"),
    "beschriftungen_liste": ("beschriftung", "beschriftungen_liste"),
    "naechste_nummer": ("beschriftung", "naechste_nummer"),
    "seq_lauf": ("beschriftung", "seq_lauf"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "beschriftung":
        from . import beschriftung as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
