"""Befehle der Hauptreiter des Bandes.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DateiBefehle": ("datei", "DateiBefehle"),
    "EinfuegenObjektBefehle": ("einfuegen_objekte", "EinfuegenObjektBefehle"),
    "KIBefehle": ("ki", "KIBefehle"),
    "PruefenBefehle": ("pruefen", "PruefenBefehle"),
    "SerienBefehle": ("serien", "SerienBefehle"),
    "TextBefehle": ("text", "TextBefehle"),
    "ZEILENABSTAENDE": ("text_absatz", "ZEILENABSTAENDE"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "einfuegen_objekte":
        from . import einfuegen_objekte as _datei
    elif datei == "text_absatz":
        from . import text_absatz as _datei
    elif datei == "datei":
        from . import datei as _datei
    elif datei == "ki":
        from . import ki as _datei
    elif datei == "pruefen":
        from . import pruefen as _datei
    elif datei == "serien":
        from . import serien as _datei
    elif datei == "text":
        from . import text as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
