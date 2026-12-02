"""Unterpaket ``objektmenues`` von ``vcl.qt.widgets.menues.dropdown``. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen). Die Namen heißen hier
``<datei>_<name>`` ohne die Endung ``_menues`` der Datei."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "FELDER": ("bild_diagramm_menues", "FELDER"),
    "FuellMenue": ("objekt_menues", "FuellMenue"),
    "FuellPalette": ("fuell_voreinstellungen", "FuellPalette"),
    "GALERIEN": ("bild_diagramm_menues", "GALERIEN"),
    "KLAPPEN": ("bild_diagramm_menues", "KLAPPEN"),
    "KonturMenue": ("objekt_menues", "KonturMenue"),
    "LayoutOptionenObjekt": ("layout_optionen_objekt", "LayoutOptionenObjekt"),
    "TEXTUREN": ("objekt_menues", "TEXTUREN"),
    "_sa": ("smartart_menues", "_sa"),
    "diagramm_sinnbild_sinnbild": ("diagramm_sinnbild", "sinnbild"),
    "elemente_popup": ("diagramm_popups", "elemente_popup"),
    "filter_popup": ("diagramm_popups", "filter_popup"),
    "formstil_werte": ("objekt_menues", "formstil_werte"),
    "formstil_zeichner": ("objekt_menues", "formstil_zeichner"),
    "formstile": ("objekt_menues", "formstile"),
    "fuell_bild": ("fuell_voreinstellungen", "fuell_bild"),
    "fuell_menue": ("fuell_voreinstellungen", "fuell_menue"),
    "graduell_paar": ("fuell_voreinstellungen", "graduell_paar"),
    "linien_bild": ("linien_voreinstellungen", "linien_bild"),
    "linien_menue": ("linien_voreinstellungen", "linien_menue"),
    "linien_schluessel": ("linien_voreinstellungen", "linien_schluessel"),
    "miniatur": ("smartart_menues", "miniatur"),
    "smartart_form_menue": ("smartart_menues", "form_menue"),
    "smartart_hierarchie_menue": ("smartart_menues", "hierarchie_menue"),
    "smartart_layout_menue": ("smartart_menues", "layout_menue"),
    "smartart_level_menue": ("smartart_menues", "level_menue"),
    "stile_menue": ("smartart_menues", "stile_menue"),
    "stile_popup": ("diagramm_popups", "stile_popup"),
    "zeichne_miniatur": ("smartart_menues", "zeichne_miniatur"),
    "zuschneiden_menue": ("bild_diagramm_menues", "zuschneiden_menue"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "smartart_menues":
        from . import smartart_menues as _datei
    elif datei == "diagramm_sinnbild":
        from . import diagramm_sinnbild as _datei
    elif datei == "objekt_menues":
        from . import objekt_menues as _datei
    elif datei == "bild_diagramm_menues":
        from . import bild_diagramm_menues as _datei
    elif datei == "diagramm_popups":
        from . import diagramm_popups as _datei
    elif datei == "fuell_voreinstellungen":
        from . import fuell_voreinstellungen as _datei
    elif datei == "layout_optionen_objekt":
        from . import layout_optionen_objekt as _datei
    elif datei == "linien_voreinstellungen":
        from . import linien_voreinstellungen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
