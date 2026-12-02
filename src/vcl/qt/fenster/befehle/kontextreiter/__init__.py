"""Unterpaket ``kontextreiter`` von ``framework.befehle``."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "BildToolsBefehle": ("bildtools", "BildToolsBefehle"),
    "DiagrammToolsBefehle": ("diagrammtools", "DiagrammToolsBefehle"),
    "FormToolsBefehle": ("formtools", "FormToolsBefehle"),
    "KontextBefehle": ("kontext", "KontextBefehle"),
    "SCHNELLLAYOUTS": ("diagrammtools", "SCHNELLLAYOUTS"),
    "SCHNELLLAYOUT_ANZEIGE": ("diagrammtools", "SCHNELLLAYOUT_ANZEIGE"),
    "SmartArtKnotenZustand": ("smartart_knoten_zustand", "SmartArtKnotenZustand"),
    "SmartArtToolsBefehle": ("smartarttools", "SmartArtToolsBefehle"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "bildtools":
        from . import bildtools as _datei
    elif datei == "diagrammtools":
        from . import diagrammtools as _datei
    elif datei == "formtools":
        from . import formtools as _datei
    elif datei == "kontext":
        from . import kontext as _datei
    elif datei == "smartart_knoten_zustand":
        from . import smartart_knoten_zustand as _datei
    elif datei == "smartarttools":
        from . import smartarttools as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
