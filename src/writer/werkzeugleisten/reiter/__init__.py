"""Die Reiter des Menübands (Datei, Start, Einfügen, Seitenlayout, Verweise, Überprüfen, Schreibhilfe, Ansicht).

Tür des Pakets: Aufrufer außerhalb importieren die Bausteine der Reiterbeschreibung (``k``, ``anordnen_knopf``, ``anordnen_gruppe``) von hier.
Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "anordnen_gruppe": ("baustein", "anordnen_gruppe"),
    "anordnen_knopf": ("baustein", "anordnen_knopf"),
    "k": ("baustein", "k"),
    "alle": ("baustein", "alle"),
    "uebrige": ("baustein", "uebrige"),
    "abschnitt_reiter_bauen": ("abschnitt_reiter", "bauen"),
    "datei_reiter_bauen": ("datei_reiter", "bauen"),
    "einfuegen_reiter_bauen": ("einfuegen_reiter", "bauen"),
    "ki_reiter_bauen": ("ki_reiter", "bauen"),
    "layout_reiter_bauen": ("layout_reiter", "bauen"),
    "start_reiter_bauen": ("start_reiter", "bauen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "baustein":
        from . import baustein as _datei
    elif datei == "abschnitt_reiter":
        from . import abschnitt_reiter as _datei
    elif datei == "datei_reiter":
        from . import datei_reiter as _datei
    elif datei == "einfuegen_reiter":
        from . import einfuegen_reiter as _datei
    elif datei == "ki_reiter":
        from . import ki_reiter as _datei
    elif datei == "layout_reiter":
        from . import layout_reiter as _datei
    elif datei == "start_reiter":
        from . import start_reiter as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
