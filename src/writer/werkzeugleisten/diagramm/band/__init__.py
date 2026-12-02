"""Reiter „Diagrammtools“ und sein Anschluss ans Framework.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DIAGRAMMTOOLS": ("kontext_reiter", "DIAGRAMMTOOLS"),
    "DiagrammAnschluss": ("anschluss", "DiagrammAnschluss"),
    "TYP_KNOEPFE": ("kontext_reiter", "TYP_KNOEPFE"),
    "TYP_VORSATZ": ("kontext_reiter", "TYP_VORSATZ"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "anschluss":
        from . import anschluss as _datei
    elif datei == "kontext_reiter":
        from . import kontext_reiter as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
