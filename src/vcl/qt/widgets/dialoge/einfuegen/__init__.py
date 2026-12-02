"""Fenster des Reiters „Einfügen“. Tür des Pakets: Aufrufer außerhalb des Pakets importieren die hier genannten Namen von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AutoTextDialog": ("einfuegen_fenster", "AutoTextDialog"),
    "BausteinDialog": ("baustein_dialog", "BausteinDialog"),
    "BereichWahl": ("bildschirmfoto", "BereichWahl"),
    "DatumDialog": ("datum_dialog", "DatumDialog"),
    "DeckblattDialog": ("einfuegen_dialoge", "DeckblattDialog"),
    "DiagrammDatenDialog": ("diagramm_daten_dialog", "DiagrammDatenDialog"),
    "DiagrammDialog": ("diagramm_fenster", "DiagrammDialog"),
    "FelderDialog": ("felder_dialog", "FelderDialog"),
    "FormDialog": ("form_dialog", "FormDialog"),
    "FormFeldDialog": ("formular_dialog", "FormFeldDialog"),
    "FormelDialog": ("einfuegen_dialoge", "FormelDialog"),
    "HyperlinkDialog": ("hyperlink_dialog", "HyperlinkDialog"),
    "ObjektDialog": ("objekt_dialog", "ObjektDialog"),
    "PiktogrammDialog": ("piktogramm_dialog", "PiktogrammDialog"),
    "SeitenzahlDialog": ("seitenzahl_dialog", "SeitenzahlDialog"),
    "SmartArtDialog": ("smart_art_dialog", "SmartArtDialog"),
    "SmartArtDialogFoto": ("smartart_dialog_foto", "SmartArtDialogFoto"),
    "SonderzeichenDialog": ("sonderzeichen_dialog", "SonderzeichenDialog"),
    "SymbolDaten": ("sonderzeichen_hilfen", "SymbolDaten"),
    "TrennerDialog": ("trenner_dialog", "TrennerDialog"),
    "WasserzeichenDialog": ("wasserzeichen_fenster", "WasserzeichenDialog"),
    "WordArtDialog": ("word_art_dialog", "WordArtDialog"),
    "ZahlDialog": ("einfuegen_fenster", "ZahlDialog"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "einfuegen_fenster":
        from . import einfuegen_fenster as _datei
    elif datei == "felder_dialog":
        from . import felder_dialog as _datei
    elif datei == "hyperlink_dialog":
        from . import hyperlink_dialog as _datei
    elif datei == "objekt_dialog":
        from . import objekt_dialog as _datei
    elif datei == "seitenzahl_dialog":
        from . import seitenzahl_dialog as _datei
    elif datei == "sonderzeichen_dialog":
        from . import sonderzeichen_dialog as _datei
    elif datei == "sonderzeichen_hilfen":
        from . import sonderzeichen_hilfen as _datei
    elif datei == "trenner_dialog":
        from . import trenner_dialog as _datei
    elif datei == "wasserzeichen_fenster":
        from . import wasserzeichen_fenster as _datei
    elif datei == "baustein_dialog":
        from . import baustein_dialog as _datei
    elif datei == "bildschirmfoto":
        from . import bildschirmfoto as _datei
    elif datei == "datum_dialog":
        from . import datum_dialog as _datei
    elif datei == "diagramm_daten_dialog":
        from . import diagramm_daten_dialog as _datei
    elif datei == "diagramm_fenster":
        from . import diagramm_fenster as _datei
    elif datei == "einfuegen_dialoge":
        from . import einfuegen_dialoge as _datei
    elif datei == "form_dialog":
        from . import form_dialog as _datei
    elif datei == "formular_dialog":
        from . import formular_dialog as _datei
    elif datei == "piktogramm_dialog":
        from . import piktogramm_dialog as _datei
    elif datei == "smart_art_dialog":
        from . import smart_art_dialog as _datei
    elif datei == "smartart_dialog_foto":
        from . import smartart_dialog_foto as _datei
    elif datei == "word_art_dialog":
        from . import word_art_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
