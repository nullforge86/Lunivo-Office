"""Rahmen, Linien und Schatten der Oberfläche.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DialogRahmen": ("dialog_rahmen", "DialogRahmen"),
    "Knopfzeile": ("dialog_rahmen", "Knopfzeile"),
    "Linie": ("linien", "Linie"),
    "LinienWahl": ("linien", "LinienWahl"),
    "RAHMEN_EINTRAEGE": ("linien", "RAHMEN_EINTRAEGE"),
    "RahmenSeiten": ("linien", "RahmenSeiten"),
    "VorschauFlaeche": ("dialog_rahmen", "VorschauFlaeche"),
    "blattschatten": ("schatten", "blattschatten"),
    "fussleiste": ("dialog_rahmen", "fussleiste"),
    "knopfzeile": ("dialog_rahmen", "knopfzeile"),
    "linien_menue_zeile": ("linien", "linien_menue_zeile"),
    "linien_symbol": ("linien", "linien_symbol"),
    "rahmen_symbol": ("linien", "rahmen_symbol"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "schatten":
        from . import schatten as _datei
    elif datei == "linien":
        from . import linien as _datei
    elif datei == "dialog_rahmen":
        from . import dialog_rahmen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
