"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AuswahlAktionen": ("auswahl_aktionen", "AuswahlAktionen"),
    "BearbeitenKlappen": ("klappen", "BearbeitenKlappen"),
    "ZwischenablageAktionen": ("zwischenablage_aktionen", "ZwischenablageAktionen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "auswahl_aktionen":
        from . import auswahl_aktionen as _datei
    elif datei == "klappen":
        from . import klappen as _datei
    elif datei == "zwischenablage_aktionen":
        from . import zwischenablage_aktionen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
