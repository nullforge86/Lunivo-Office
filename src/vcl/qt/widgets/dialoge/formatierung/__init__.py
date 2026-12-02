"""Text- und Objektformatierung.

Tür des Pakets ``vcl.qt.widgets.dialoge.formatierung``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "ABSATZ": ("absatz_dialog", "ABSATZ"),
    "AbsatzDialog": ("absatz_dialog", "AbsatzDialog"),
    "Abschnitt": ("texteffekt_dialog_hilfen", "Abschnitt"),
    "AutoFelderMixin": ("auto_felder_mixin", "AutoFelderMixin"),
    "FormatvorlageDialog": ("formatvorlage_dialog", "FormatvorlageDialog"),
    "NurDreiEffekteMixin": ("effekte_drei_mixin", "NurDreiEffekteMixin"),
    "ObjektFormatPanel": ("objekt_format_panel", "ObjektFormatPanel"),
    "RahmenSchattierungDialog": ("rahmen_schattierung_dialog", "RahmenSchattierungDialog"),
    "RubyDialog": ("ruby_dialog", "RubyDialog"),
    "SchreibweiseDialog": ("schreibweise_dialog", "SchreibweiseDialog"),
    "SchriftartDialog": ("schriftart_dialog", "SchriftartDialog"),
    "TextFormatLeiste": ("text_format", "TextFormatLeiste"),
    "TextFuellartenMixin": ("text_fuellarten_mixin", "TextFuellartenMixin"),
    "TextPanel": ("objektformat_panel_hilfen", "_TextPanel"),
    "TexteffektDialog": ("texteffekt_dialog", "TexteffektDialog"),
    "TexteffektPanel": ("texteffekt_panel", "TexteffektPanel"),
    "TextfeldAbschnitt": ("textfeld_abschnitt", "TextfeldAbschnitt"),
    "UmschlosseneZeichenDialog": ("umschlossen_dialog", "UmschlosseneZeichenDialog"),
    "aus_zeichen": ("text_format", "aus_zeichen"),
    "groesse_feld": ("text_format", "groesse_feld"),
    "schrift_feld": ("text_format", "schrift_feld"),
    "schriftart_dialog_ZEICHEN": ("schriftart_dialog", "ZEICHEN"),
    "text_format_ZEICHEN": ("text_format", "ZEICHEN"),
    "werte_an_marke": ("absatz_dialog", "werte_an_marke"),
    "werte_von": ("absatz_dialog", "werte_von"),
    "zu_zeichen": ("text_format", "zu_zeichen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "absatz_dialog":
        from . import absatz_dialog as _datei
    elif datei == "auto_felder_mixin":
        from . import auto_felder_mixin as _datei
    elif datei == "effekte_drei_mixin":
        from . import effekte_drei_mixin as _datei
    elif datei == "formatvorlage_dialog":
        from . import formatvorlage_dialog as _datei
    elif datei == "objekt_format_panel":
        from . import objekt_format_panel as _datei
    elif datei == "objektformat_panel_hilfen":
        from . import objektformat_panel_hilfen as _datei
    elif datei == "rahmen_schattierung_dialog":
        from . import rahmen_schattierung_dialog as _datei
    elif datei == "ruby_dialog":
        from . import ruby_dialog as _datei
    elif datei == "schreibweise_dialog":
        from . import schreibweise_dialog as _datei
    elif datei == "schriftart_dialog":
        from . import schriftart_dialog as _datei
    elif datei == "text_format":
        from . import text_format as _datei
    elif datei == "text_fuellarten_mixin":
        from . import text_fuellarten_mixin as _datei
    elif datei == "texteffekt_dialog":
        from . import texteffekt_dialog as _datei
    elif datei == "texteffekt_dialog_hilfen":
        from . import texteffekt_dialog_hilfen as _datei
    elif datei == "texteffekt_panel":
        from . import texteffekt_panel as _datei
    elif datei == "textfeld_abschnitt":
        from . import textfeld_abschnitt as _datei
    elif datei == "umschlossen_dialog":
        from . import umschlossen_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
