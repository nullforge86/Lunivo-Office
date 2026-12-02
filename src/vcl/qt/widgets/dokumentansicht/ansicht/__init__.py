"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AbsatzSymbol": ("absatz_symbol", "AbsatzSymbol"),
    "DokumentAnsicht": ("dokument_ansicht", "DokumentAnsicht"),
    "HOEHE": ("lineal_hilfen", "HOEHE"),
    "LinealH": ("lineal_h", "LinealH"),
    "LinealV": ("lineal_v", "LinealV"),
    "aktiv": ("vorschau_ansicht", "aktiv"),
    "beenden": ("vorschau_ansicht", "beenden"),
    "zeigen": ("vorschau_ansicht", "zeigen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "absatz_symbol":
        from . import absatz_symbol as _datei
    elif datei == "dokument_ansicht":
        from . import dokument_ansicht as _datei
    elif datei == "lineal_h":
        from . import lineal_h as _datei
    elif datei == "lineal_hilfen":
        from . import lineal_hilfen as _datei
    elif datei == "lineal_v":
        from . import lineal_v as _datei
    elif datei == "vorschau_ansicht":
        from . import vorschau_ansicht as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
