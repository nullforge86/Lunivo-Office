"""Fenster der Funktion „Verweise“. Tür des Pakets: Aufrufer außerhalb des Pakets importieren die hier genannten Namen von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "BeschriftungDialog": ("beschriftung_dialog", "BeschriftungDialog"),
    "IndexeintragDialog": ("indexeintrag_dialog", "IndexeintragDialog"),
    "InhaltsverzeichnisDialog": ("inhaltsverzeichnis_dialog", "InhaltsverzeichnisDialog"),
    "QuelleDialog": ("quelle_dialog", "QuelleDialog"),
    "QuellenDialog": ("quellen_dialog", "QuellenDialog"),
    "QuerverweisDialog": ("querverweis_dialog", "QuerverweisDialog"),
    "TextmarkeDialog": ("textmarke_dialog", "TextmarkeDialog"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "inhaltsverzeichnis_dialog":
        from . import inhaltsverzeichnis_dialog as _datei
    elif datei == "beschriftung_dialog":
        from . import beschriftung_dialog as _datei
    elif datei == "indexeintrag_dialog":
        from . import indexeintrag_dialog as _datei
    elif datei == "quelle_dialog":
        from . import quelle_dialog as _datei
    elif datei == "quellen_dialog":
        from . import quellen_dialog as _datei
    elif datei == "querverweis_dialog":
        from . import querverweis_dialog as _datei
    elif datei == "textmarke_dialog":
        from . import textmarke_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
