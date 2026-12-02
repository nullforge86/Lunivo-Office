"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "KIDienst": ("ki_dienst", "KIDienst"),
    "WritingAssistant": ("korrektur_dienst", "WritingAssistant"),
    "pruefe": ("barrierefreiheit", "pruefe"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "barrierefreiheit":
        from . import barrierefreiheit as _datei
    elif datei == "ki_dienst":
        from . import ki_dienst as _datei
    elif datei == "korrektur_dienst":
        from . import korrektur_dienst as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
