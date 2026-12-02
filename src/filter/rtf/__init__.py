"""RTF direkt lesen — ohne Umwandlungsprogramm (Microsoft RTF 1.9), Qt-frei.

Der Zerleger sammelt Text, Formate, Tabellen und Bildbytes; ``rtf_dokument_leser`` setzt sie direkt in ``core.dokument`` um. 15 Twip = 1 px bei 96 dpi.

Tür des Pakets ``filter.rtf``: Aufrufer außerhalb des Pakets importieren nur von hier. Die Dateien werden erst beim ersten Zugriff auf einen
ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "_ausrichtung_seite": ("rtf_basis", "_ausrichtung_seite"),
    "lese_rtf_dokument": ("rtf_dokument_leser", "lese_rtf_dokument"),
    "rtf_modell_daten": ("rtf_modell_schreiber", "rtf_modell_daten"),
    "verluste_melden": ("rtf_basis", "verluste_melden"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "rtf_modell_schreiber":
        from . import rtf_modell_schreiber as _datei
    elif datei == "rtf_basis":
        from . import rtf_basis as _datei
    elif datei == "rtf_dokument_leser":
        from . import rtf_dokument_leser as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
