"""Diagramm- und SmartArt-Bausteine.

Tür des Pakets ``vcl.qt.widgets.objektwerkzeuge.diagramme``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DiagrammFormatPanel": ("diagramm_format_panel", "DiagrammFormatPanel"),
    "SmartArtFormatPanel": ("smartart_format_panel", "SmartArtFormatPanel"),
    "stile_galerie_org": ("smartart_stil_kacheln", "stile_galerie_org"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "diagramm_format_panel":
        from . import diagramm_format_panel as _datei
    elif datei == "smartart_format_panel":
        from . import smartart_format_panel as _datei
    elif datei == "smartart_stil_kacheln":
        from . import smartart_stil_kacheln as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
