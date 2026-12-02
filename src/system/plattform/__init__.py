"""Tür des Pakets ``system.plattform``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "LINUX": ("sprachausgabe", "LINUX"),
    "SperreBelegt": ("sperre", "SperreBelegt"),
    "abspieler": ("sprachausgabe", "abspieler"),
    "beenden": ("prozess", "beenden"),
    "einrichten": ("protokoll", "einrichten"),
    "hinweis_fehlt": ("sprachausgabe", "hinweis_fehlt"),
    "programmname": ("sprachausgabe", "programmname"),
    "sperr_ordner": ("sperre", "sperr_ordner"),
    "sperre_freigeben": ("sperre", "sperre_freigeben"),
    "sperre_oeffnen": ("sperre", "sperre_oeffnen"),
    "starten": ("prozess", "starten"),
    "system_da": ("sprachausgabe", "system_da"),
    "system_sprechen": ("sprachausgabe", "system_sprechen"),
    "system_stimmen": ("sprachausgabe", "system_stimmen"),
    "system_stoppen": ("sprachausgabe", "system_stoppen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "prozess":
        from . import prozess as _datei
    elif datei == "sperre":
        from . import sperre as _datei
    elif datei == "sprachausgabe":
        from . import sprachausgabe as _datei
    elif datei == "protokoll":
        from . import protokoll as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
