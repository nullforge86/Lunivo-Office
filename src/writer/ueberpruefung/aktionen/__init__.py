from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AenderungsAktionen": ("aenderungs_aktionen", "AenderungsAktionen"),
    "AnzeigeAktionen": ("anzeige_aktionen", "AnzeigeAktionen"),
    "NotenAktionen": ("noten_aktionen", "NotenAktionen"),
    "UeberpruefenZustaende": ("zustaende", "UeberpruefenZustaende"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "aenderungs_aktionen":
        from . import aenderungs_aktionen as _datei
    elif datei == "anzeige_aktionen":
        from . import anzeige_aktionen as _datei
    elif datei == "noten_aktionen":
        from . import noten_aktionen as _datei
    elif datei == "zustaende":
        from . import zustaende as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
