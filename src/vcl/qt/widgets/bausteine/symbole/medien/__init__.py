"""Medien- und Bildbausteine. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "ARTEN": ("umbruch_symbole", "ARTEN"),
    "AlternativtextAbschnitt": ("alternativtext_abschnitt", "AlternativtextAbschnitt"),
    "BILD_ENDUNGEN": ("bildformate", "BILD_ENDUNGEN"),
    "BILD_FILTER": ("bildformate", "BILD_FILTER"),
    "BILD_MUSTER": ("bildformate", "BILD_MUSTER"),
    "BildAlternativtextPanel": ("bild_alternativtext_panel", "BildAlternativtextPanel"),
    "BildExportAnsicht": ("bild_export", "BildExportAnsicht"),
    "BildZoomFenster": ("bild_zoom", "BildZoomFenster"),
    "datei_symbol": ("datei_symbole", "datei_symbol"),
    "design_zeichner": ("design_bildchen", "design_zeichner"),
    "effekt_zeichner": ("design_bildchen", "effekt_zeichner"),
    "farbreihe_zeichner": ("design_bildchen", "farbreihe_zeichner"),
    "format_zeichner": ("seiten_bildchen", "format_zeichner"),
    "liste_zeichner": ("listen_symbole", "liste_zeichner"),
    "papier_zeichner": ("seiten_bildchen", "papier_zeichner"),
    "plus_zeichner": ("seiten_bildchen", "plus_zeichner"),
    "raender_zeichner": ("seiten_bildchen", "raender_zeichner"),
    "schriftpaar_zeichner": ("design_bildchen", "schriftpaar_zeichner"),
    "seitenzahl_zeichner": ("seiten_bildchen", "seitenzahl_zeichner"),
    "textrichtung_zeichner": ("seiten_bildchen", "textrichtung_zeichner"),
    "umbruch_zeichner": ("umbruch_symbole", "umbruch_zeichner"),
    "wasserzeichen_vorschau": ("seiten_bildchen", "wasserzeichen_vorschau"),
    "wasserzeichen_zeichner": ("seiten_bildchen", "wasserzeichen_zeichner"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "alternativtext_abschnitt":
        from . import alternativtext_abschnitt as _datei
    elif datei == "bild_alternativtext_panel":
        from . import bild_alternativtext_panel as _datei
    elif datei == "bild_export":
        from . import bild_export as _datei
    elif datei == "bild_zoom":
        from . import bild_zoom as _datei
    elif datei == "bildformate":
        from . import bildformate as _datei
    elif datei == "datei_symbole":
        from . import datei_symbole as _datei
    elif datei == "design_bildchen":
        from . import design_bildchen as _datei
    elif datei == "listen_symbole":
        from . import listen_symbole as _datei
    elif datei == "umbruch_symbole":
        from . import umbruch_symbole as _datei
    elif datei == "seiten_bildchen":
        from . import seiten_bildchen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
