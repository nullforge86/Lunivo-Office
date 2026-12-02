"""Aktionen und Klappen des Kontext-Reiters „Texttools“, je Funktionsgruppe eine Datei.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "TextToolsAbsatz": ("absatz", "TextToolsAbsatz"),
    "TextToolsAnschluss": ("anschluss", "TextToolsAnschluss"),
    "TextToolsForm": ("form", "TextToolsForm"),
    "TextToolsNavigation": ("navigation", "TextToolsNavigation"),
    "TextToolsSchrift": ("schrift", "TextToolsSchrift"),
    "TextToolsStile": ("stile", "TextToolsStile"),
    "TextToolsVerknuepfung": ("verknuepfung", "TextToolsVerknuepfung"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "absatz":
        from . import absatz as _datei
    elif datei == "anschluss":
        from . import anschluss as _datei
    elif datei == "form":
        from . import form as _datei
    elif datei == "navigation":
        from . import navigation as _datei
    elif datei == "schrift":
        from . import schrift as _datei
    elif datei == "stile":
        from . import stile as _datei
    elif datei == "verknuepfung":
        from . import verknuepfung as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
