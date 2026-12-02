"""Schriften und Texte der Oberfläche.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "GENERISCH_MONOSPACE": ("schriftarten", "GENERISCH_MONOSPACE"),
    "SANS": ("schriftarten", "SANS"),
    "SERIF": ("schriftarten", "SERIF"),
    "auffrischen": ("texte", "auffrischen"),
    "hinweis_label": ("texte", "hinweis_label"),
    "hinweis_stil": ("texte", "hinweis_stil"),
    "kleintext_label": ("texte", "kleintext_label"),
    "marke_faerben": ("texte", "marke_faerben"),
    "md_escape": ("beschriftung", "md_escape"),
    "md_label": ("beschriftung", "md_label"),
    "text_label": ("beschriftung", "text_label"),
    "trennlinie": ("texte", "trennlinie"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "texte":
        from . import texte as _datei
    elif datei == "beschriftung":
        from . import beschriftung as _datei
    elif datei == "schriftarten":
        from . import schriftarten as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
