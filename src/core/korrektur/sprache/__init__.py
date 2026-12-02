"""Tür des Pakets ``core.korrektur.sprache``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "_klang_fund_wort": ("klangpruefung", "_klang_fund_wort"),
    "de_schluessel": ("phonetik", "de_schluessel"),
    "gleicher_anfang": ("phonetik", "gleicher_anfang"),
    "ist_teilfolge": ("phonetik", "ist_teilfolge"),
    "pruefe_klang": ("klangpruefung", "pruefe_klang"),
    "vorschlaege_fuer": ("klang", "vorschlaege_fuer"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "klangpruefung":
        from . import klangpruefung as _datei
    elif datei == "phonetik":
        from . import phonetik as _datei
    elif datei == "klang":
        from . import klang as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
