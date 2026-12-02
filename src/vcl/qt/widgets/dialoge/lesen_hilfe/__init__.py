"""Tür des Pakets ``vcl.qt.widgets.dialoge.lesen_hilfe``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "HilfeFenster": ("hilfe_dialoge", "HilfeFenster"),
    "HilfeWannDialog": ("welche_hilfe", "HilfeWannDialog"),
    "LesehilfeDialog": ("lesehilfe_dialog", "LesehilfeDialog"),
    "PAPIERTOENE": ("lesehilfe_dialog", "PAPIERTOENE"),
    "SilbenDialog": ("silben_dialog", "SilbenDialog"),
    "erweiterungen": ("hilfe_dialoge", "erweiterungen"),
    "erweiterungen_inhalt": ("hilfe_dialoge", "erweiterungen_inhalt"),
    "handbuch": ("hilfe_dialoge", "handbuch"),
    "handbuch_ansicht": ("hilfe_dialoge", "handbuch_ansicht"),
    "handbuch_inhalt": ("hilfe_dialoge", "handbuch_inhalt"),
    "tastenkuerzel": ("hilfe_dialoge", "tastenkuerzel"),
    "tastenkuerzel_inhalt": ("hilfe_dialoge", "tastenkuerzel_inhalt"),
    "ueber": ("hilfe_dialoge", "ueber"),
    "ueber_inhalt": ("hilfe_dialoge", "ueber_inhalt"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "hilfe_dialoge":
        from . import hilfe_dialoge as _datei
    elif datei == "lesehilfe_dialog":
        from . import lesehilfe_dialog as _datei
    elif datei == "silben_dialog":
        from . import silben_dialog as _datei
    elif datei == "welche_hilfe":
        from . import welche_hilfe as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
