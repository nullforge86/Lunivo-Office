"""Unterpaket ``auswahl`` von ``vcl.qt.widgets.menues.dropdown``.

Tür des Pakets: Aufrufer außerhalb importieren ``RasterAuswahl`` und ``zeilenkachel`` von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "FarbFeld": ("farb_feld", "FarbFeld"),
    "FarbKnopf": ("farb_knopf", "FarbKnopf"),
    "FarbPalette": ("farb_palette", "FarbPalette"),
    "RahmenMenue": ("rahmen_menue", "RahmenMenue"),
    "RasterAuswahl": ("raster_auswahl", "RasterAuswahl"),
    "StrichAuswahl": ("strich_auswahl", "StrichAuswahl"),
    "SymbolWahl": ("symbol_auswahl", "SymbolWahl"),
    "ZellenRaster": ("zellen_raster", "ZellenRaster"),
    "_symbol": ("raster_auswahl", "_symbol"),
    "farb_symbol": ("farbpalette", "farb_symbol"),
    "textkachel": ("raster_auswahl", "textkachel"),
    "weitere_farben": ("farbpalette", "weitere_farben"),
    "zeilenkachel": ("raster_auswahl", "zeilenkachel"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "raster_auswahl":
        from . import raster_auswahl as _datei
    elif datei == "farbpalette":
        from . import farbpalette as _datei
    elif datei == "zellen_raster":
        from . import zellen_raster as _datei
    elif datei == "farb_feld":
        from . import farb_feld as _datei
    elif datei == "farb_knopf":
        from . import farb_knopf as _datei
    elif datei == "farb_palette":
        from . import farb_palette as _datei
    elif datei == "rahmen_menue":
        from . import rahmen_menue as _datei
    elif datei == "strich_auswahl":
        from . import strich_auswahl as _datei
    elif datei == "symbol_auswahl":
        from . import symbol_auswahl as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
