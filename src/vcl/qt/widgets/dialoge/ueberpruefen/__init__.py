"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "SchutzDialog": ("schutz_dialog", "SchutzDialog"),
    "WoerterDialog": ("woerter_dialog", "WoerterDialog"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "schutz_dialog":
        from . import schutz_dialog as _datei
    elif datei == "woerter_dialog":
        from . import woerter_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
