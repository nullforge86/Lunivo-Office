"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DocTabs": ("dokument_reiter", "DocTabs"),
    "DocumentTab": ("dokument_bereich", "DocumentTab"),
    "NavigationPanel": ("navigation_panel", "NavigationPanel"),
    "SEITEN": ("navigation_hilfen", "SEITEN"),
    "TITEL": ("navigation_panel", "TITEL"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "dokument_bereich":
        from . import dokument_bereich as _datei
    elif datei == "dokument_reiter":
        from . import dokument_reiter as _datei
    elif datei == "navigation_hilfen":
        from . import navigation_hilfen as _datei
    elif datei == "navigation_panel":
        from . import navigation_panel as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
