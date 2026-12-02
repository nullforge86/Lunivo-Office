"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "KommentarAktionen": ("kommentar_aktionen", "KommentarAktionen"),
    "MarkupKlappen": ("klappen_markup", "MarkupKlappen"),
    "PruefenKlappen": ("klappen_pruefen", "PruefenKlappen"),
    "SchutzAktionen": ("schutz_aktionen", "SchutzAktionen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "klappen_markup":
        from . import klappen_markup as _datei
    elif datei == "klappen_pruefen":
        from . import klappen_pruefen as _datei
    elif datei == "kommentar_aktionen":
        from . import kommentar_aktionen as _datei
    elif datei == "schutz_aktionen":
        from . import schutz_aktionen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
