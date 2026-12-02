"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "HilfeAktionen": ("hilfe_aktionen", "HilfeAktionen"),
    "OberflaecheAktionen": ("oberflaeche_aktionen", "OberflaecheAktionen"),
    "ZoomAktionen": ("zoom_aktionen", "ZoomAktionen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "hilfe_aktionen":
        from . import hilfe_aktionen as _datei
    elif datei == "oberflaeche_aktionen":
        from . import oberflaeche_aktionen as _datei
    elif datei == "zoom_aktionen":
        from . import zoom_aktionen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
