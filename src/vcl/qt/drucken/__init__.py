"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Ausgabe": ("drucken", "Ausgabe"),
    "BildWahl": ("bild_export", "BildWahl"),
    "FORMATE": ("bild_export", "FORMATE"),
    "PAPIER": ("drucken", "PAPIER"),
    "PRO_BLATT": ("drucken", "PRO_BLATT"),
    "QUALITAET": ("bild_export", "QUALITAET"),
    "Zwischenseiten": ("drucken", "Zwischenseiten"),
    "bilder_schreiben": ("bild_export", "bilder_schreiben"),
    "blatt_zeichnen": ("drucken", "blatt_zeichnen"),
    "drucken_drucken": ("drucken", "drucken"),
    "papier_name": ("drucken", "papier_name"),
    "seiten_nach_wahl": ("drucken", "seiten_nach_wahl"),
    "seitenzahl": ("drucken", "seitenzahl"),
    "vorschau_bild": ("drucken", "vorschau_bild"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "bild_export":
        from . import bild_export as _datei
    elif datei == "drucken":
        from . import drucken as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
