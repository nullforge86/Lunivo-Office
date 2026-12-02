"""Tür des Pakets ``core.referenzen.literaturverzeichnis``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "TYPEN": ("literatur", "TYPEN"),
    "ZITIERWEISEN": ("literatur", "ZITIERWEISEN"),
    "eintrag": ("literatur", "eintrag"),
    "literaturverzeichnis": ("literatur", "literaturverzeichnis"),
    "quelle_tag_quelle_tag": ("quelle_tag", "quelle_tag"),
    "zitat_einfuegen": ("zitat", "zitat_einfuegen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "literatur":
        from . import literatur as _datei
    elif datei == "quelle_tag":
        from . import quelle_tag as _datei
    elif datei == "zitat":
        from . import zitat as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
