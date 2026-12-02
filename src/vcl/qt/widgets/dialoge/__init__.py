"""Fenster (Dialoge) der Oberfläche. Tür des Pakets: Aufrufer außerhalb des Pakets importieren die hier genannten Namen von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "BildGroesseDialog": ("bild_groesse_dialog", "BildGroesseDialog"),
    "BildZuschneidenDialog": ("dokument_dialoge", "BildZuschneidenDialog"),
    "HeaderFooterDialog": ("dokument_dialoge", "HeaderFooterDialog"),
    "OberflaecheDialog": ("oberflaeche_dialoge", "OberflaecheDialog"),
    "OptionenAnsicht": ("optionen", "OptionenAnsicht"),
    "OptionenDialog": ("optionen", "OptionenDialog"),
    "PageSetupDialog": ("dokument_dialoge", "PageSetupDialog"),
    "RegisterAnpassenDialog": ("oberflaeche_dialoge", "RegisterAnpassenDialog"),
    "SchnellzugriffDialog": ("oberflaeche_dialoge", "SchnellzugriffDialog"),
    "SymbolTauschenDialog": ("symbol_tauschen_dialog", "SymbolTauschenDialog"),
    "TabellenEigenschaftenDialog": ("tabellen_eigenschaften_dialog", "TabellenEigenschaftenDialog"),
    "TableDialog": ("table_dialog", "TableDialog"),
    "ZoomDialog": ("zoom_dialog", "ZoomDialog"),
    "lade_json": ("oberflaeche_dialoge_hilfen", "lade_json"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "dokument_dialoge":
        from . import dokument_dialoge as _datei
    elif datei == "bild_groesse_dialog":
        from . import bild_groesse_dialog as _datei
    elif datei == "oberflaeche_dialoge":
        from . import oberflaeche_dialoge as _datei
    elif datei == "oberflaeche_dialoge_hilfen":
        from . import oberflaeche_dialoge_hilfen as _datei
    elif datei == "optionen":
        from . import optionen as _datei
    elif datei == "symbol_tauschen_dialog":
        from . import symbol_tauschen_dialog as _datei
    elif datei == "tabellen_eigenschaften_dialog":
        from . import tabellen_eigenschaften_dialog as _datei
    elif datei == "table_dialog":
        from . import table_dialog as _datei
    elif datei == "zoom_dialog":
        from . import zoom_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
