"""Tür des Pakets ``framework.befehle.felder``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AKTIONEN": ("formular", "AKTIONEN"),
    "AKTION_DRUCKEN": ("formular", "AKTION_DRUCKEN"),
    "AKTION_PDF": ("formular", "AKTION_PDF"),
    "AKTION_ZURUECKSETZEN": ("formular", "AKTION_ZURUECKSETZEN"),
    "DATUMSFORMAT": ("formular", "DATUMSFORMAT"),
    "alle_zuruecksetzen": ("formular", "alle_zuruecksetzen"),
    "einfuegen": ("formular", "einfuegen"),
    "ersetzen": ("formular", "ersetzen"),
    "feld_an": ("formular", "feld_an"),
    "ist_leer": ("formular", "ist_leer"),
    "kasten_umschalten": ("formular", "kasten_umschalten"),
    "meta": ("formular", "meta"),
    "nur_formulardaten": ("formular", "nur_formulardaten"),
    "wert_von": ("formular", "wert_von"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "formular":
        from . import formular as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
