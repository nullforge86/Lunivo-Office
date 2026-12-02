"""Befehle des Bandes, die am Hauptfenster hängen.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "EINFUEGEN": ("tabellenaktionen", "EINFUEGEN"),
    "FreiMenue": ("hilfen", "FreiMenue"),
    "GRUPPEN": ("tabellenaktionen", "GRUPPEN"),
    "LOESCHEN": ("tabellenaktionen", "LOESCHEN"),
    "_farbfeld": ("hilfen", "_farbfeld"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "hilfen":
        from . import hilfen as _datei
    elif datei == "tabellenaktionen":
        from . import tabellenaktionen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
