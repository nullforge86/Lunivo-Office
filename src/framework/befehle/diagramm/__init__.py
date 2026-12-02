"""Tür des Pakets ``framework.befehle.diagramm``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DiagrammBefehle": ("befehle", "DiagrammBefehle"),
    "KEIN_DIAGRAMM": ("befehle", "KEIN_DIAGRAMM"),
    "Typgruppe": ("typen", "Typgruppe"),
    "Typkachel": ("typen", "Typkachel"),
    "WEITERE_OPTIONEN": ("menues", "WEITERE_OPTIONEN"),
    "elemente": ("menues", "elemente"),
    "tabelle_aufraeumen": ("datentabelle", "aufraeumen"),
    "typgruppen": ("menues", "typgruppen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "befehle":
        from . import befehle as _datei
    elif datei == "datentabelle":
        from . import datentabelle as _datei
    elif datei == "menues":
        from . import menues as _datei
    elif datei == "typen":
        from . import typen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
