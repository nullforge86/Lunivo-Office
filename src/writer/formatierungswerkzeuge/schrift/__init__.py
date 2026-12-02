"""Steuerung der Schriftwerkzeuge (Silbenfarben)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "einstellung_lesen": ("silbenfarben", "einstellung_lesen"),
    "einstellung_speichern": ("silbenfarben", "einstellung_speichern"),
    "farben": ("silbenfarben", "farben"),
    "fuer_den_druck": ("silbenfarben", "fuer_den_druck"),
    "katalog": ("silbenfarben", "katalog"),
    "neue_einstellung": ("silbenfarben", "neue_einstellung"),
    "silben": ("silbenfarben", "silben"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "silbenfarben":
        from . import silbenfarben as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
