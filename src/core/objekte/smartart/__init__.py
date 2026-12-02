"""Tür des Pakets ``core.objekte.smartart``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "baum": ("smartart_zeichnen_daten", "baum"),
    "beginnen": ("smartart_zeichnen_daten", "beginnen"),
    "format_von": ("smartart_zeichnen_daten", "format_von"),
    "grundschrift_setzen": ("smartart_zeichnen_daten", "grundschrift_setzen"),
    "gruppen": ("smartart_zeichnen_daten", "gruppen"),
    "schrift": ("smartart_zeichnen_daten", "schrift"),
    "schrift_uebernehmen": ("smartart_zeichnen_daten", "schrift_uebernehmen"),
    "ANZEIGENAMEN": ("smartart_daten", "ANZEIGENAMEN"),
    "BESCHREIBUNGEN": ("smartart_daten", "BESCHREIBUNGEN"),
    "BULLET": ("smartart_daten", "BULLET"),
    "FARBEN": ("smartart_daten", "FARBEN"),
    "FORMAT_SCHLUESSEL": ("smartart_daten", "FORMAT_SCHLUESSEL"),
    "HIERARCHIEN": ("smartart_daten", "HIERARCHIEN"),
    "HIERARCHIE_LAYOUTS": ("smartart_daten", "HIERARCHIE_LAYOUTS"),
    "LAYOUTS": ("smartart_daten", "LAYOUTS"),
    "LAYOUT_KATALOG": ("smartart_daten", "LAYOUT_KATALOG"),
    "MUSTER": ("smartart_daten", "MUSTER"),
    "STANDARD_LAYOUT": ("smartart_daten", "STANDARD_LAYOUT"),
    "STILE": ("smartart_daten", "STILE"),
    "_format_mischen": ("smartart_daten", "_format_mischen"),
    "_index": ("smartart_daten", "_index"),
    "_knotentext": ("smartart_daten", "_knotentext"),
    "aufzaehlung": ("smartart_daten", "aufzaehlung"),
    "einfuegen_daten": ("smartart_daten", "einfuegen_daten"),
    "form_einfuegen": ("smartart_daten", "form_einfuegen"),
    "format_lesen": ("smartart_daten", "format_lesen"),
    "kann": ("smartart_daten", "kann"),
    "knoten_gewaehlt": ("smartart_daten", "knoten_gewaehlt"),
    "knoten_text": ("smartart_daten", "knoten_text"),
    "knoten_von": ("smartart_daten", "knoten_von"),
    "knoten_waehlbar": ("smartart_daten", "knoten_waehlbar"),
    "level": ("smartart_daten", "level"),
    "text_aus_knoten": ("smartart_daten", "text_aus_knoten"),
    "text_gegen_knoten": ("smartart_daten", "text_gegen_knoten"),
    "verschieben": ("smartart_daten", "verschieben"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "smartart_zeichnen_daten":
        from . import smartart_zeichnen_daten as _datei
    elif datei == "smartart_daten":
        from . import smartart_daten as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
