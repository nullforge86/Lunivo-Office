"""Tür des Pakets ``core.korrektur.grammatik``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "_ist_zusammensetzung": ("zusammenschreibung", "_ist_zusammensetzung"),
    "pruefe_kongruenz": ("satzbau", "pruefe_kongruenz"),
    "pruefe_satzbau": ("satzbau", "pruefe_satzbau"),
    "pruefe_satzende": ("satzbau", "pruefe_satzende"),
    "pruefe_zusammengeschrieben": ("zusammenschreibung", "pruefe_zusammengeschrieben"),
    "trenne_zusammen": ("zusammenschreibung", "trenne_zusammen"),
    "verwechslungen": ("zusammenschreibung", "verwechslungen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "satzbau":
        from . import satzbau as _datei
    elif datei == "zusammenschreibung":
        from . import zusammenschreibung as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
