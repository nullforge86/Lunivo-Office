"""Wiederverwendbare Widgets (Symbole, Fließlayout, Live-Vorschau, Minisymbolleiste).

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "LeseEndeKnopf": ("lese_ende_knopf", "LeseEndeKnopf"),
    "LiveVorschau": ("live_vorschau", "LiveVorschau"),
    "MiniLeiste": ("mini_leiste", "MiniLeiste"),
    "SchwebKnopf": ("schweb_knopf", "SchwebKnopf"),
    "Ueberfahren": ("live_vorschau", "Ueberfahren"),
    "VorschauCombo": ("live_vorschau", "VorschauCombo"),
    "VorschauFontCombo": ("live_vorschau", "VorschauFontCombo"),
    "_pixmap": ("symbole", "_pixmap"),
    "absatz_fragmente": ("textfeld_fragmente", "absatz_fragmente"),
    "alle_neu": ("symbole", "alle_neu"),
    "eigene_zeichnung": ("symbole", "eigene_zeichnung"),
    "hat": ("symbole", "hat"),
    "in_rechteck": ("symbole", "in_rechteck"),
    "katalog": ("symbole", "katalog"),
    "katalog_bild": ("symbole", "katalog_bild"),
    "leeren": ("symbole", "leeren"),
    "menue_bauen": ("kontextmenue", "menue_bauen"),
    "objektmenue_bauen": ("kontextmenue", "objektmenue_bauen"),
    "pfad_bild": ("symbole", "pfad_bild"),
    "pfade_original": ("symbole", "pfade_original"),
    "setze": ("symbole", "setze"),
    "svg_datei": ("symbole", "svg_datei"),
    "symbolbild": ("symbole", "icon"),
    "uebersteuern": ("symbole", "uebersteuern"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "symbole":
        from . import symbole as _datei
    elif datei == "kontextmenue":
        from . import kontextmenue as _datei
    elif datei == "lese_ende_knopf":
        from . import lese_ende_knopf as _datei
    elif datei == "live_vorschau":
        from . import live_vorschau as _datei
    elif datei == "mini_leiste":
        from . import mini_leiste as _datei
    elif datei == "schweb_knopf":
        from . import schweb_knopf as _datei
    elif datei == "textfeld_fragmente":
        from . import textfeld_fragmente as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
