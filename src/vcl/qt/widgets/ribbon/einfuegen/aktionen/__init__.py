"""Aktionen und Klappen des Reiters „Einfügen“, je Funktionsgruppe eine Datei.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "EinfuegenBausteine": ("bausteine", "EinfuegenBausteine"),
    "EinfuegenDateien": ("dateien", "EinfuegenDateien"),
    "EinfuegenSeiten": ("seiten", "EinfuegenSeiten"),
    "EinfuegenSeitenzahlen": ("seitenzahlen", "EinfuegenSeitenzahlen"),
    "EinfuegenSymbolbild": ("symbolbild", "EinfuegenSymbolbild"),
    "EinfuegenSymbole": ("symbole", "EinfuegenSymbole"),
    "EinfuegenTabellen": ("tabellen", "EinfuegenTabellen"),
    "EinfuegenTextfelder": ("textfelder", "EinfuegenTextfelder"),
    "EinfuegenVerzeichnisse": ("verzeichnisse", "EinfuegenVerzeichnisse"),
    "EinfuegenWasserzeichen": ("wasserzeichen", "EinfuegenWasserzeichen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "bausteine":
        from . import bausteine as _datei
    elif datei == "dateien":
        from . import dateien as _datei
    elif datei == "seiten":
        from . import seiten as _datei
    elif datei == "seitenzahlen":
        from . import seitenzahlen as _datei
    elif datei == "symbolbild":
        from . import symbolbild as _datei
    elif datei == "symbole":
        from . import symbole as _datei
    elif datei == "tabellen":
        from . import tabellen as _datei
    elif datei == "textfelder":
        from . import textfelder as _datei
    elif datei == "verzeichnisse":
        from . import verzeichnisse as _datei
    elif datei == "wasserzeichen":
        from . import wasserzeichen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
