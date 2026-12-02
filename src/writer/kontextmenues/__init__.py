"""Kontextabhängige Reiter: Tabellen, Bilder/Formen, Kopf-/Fußzeile, Formulare.

Tür des Pakets ``writer.kontextmenues``: Aufrufer außerhalb des Pakets importieren nur von hier. Die Dateien werden erst beim ersten Zugriff auf
einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "BILDTOOLS": ("bild_werkzeuge", "BILDTOOLS"),
    "SMARTARTTOOLS": ("bild_werkzeuge", "SMARTARTTOOLS"),
    "TABELLENSTIL": ("tabellen_werkzeuge", "TABELLENSTIL"),
    "TABELLENTOOLS": ("tabellen_werkzeuge", "TABELLENTOOLS"),
    "TEXTTOOLS": ("text_werkzeuge", "TEXTTOOLS"),
    "ZEICHENTOOLS": ("bild_werkzeuge", "ZEICHENTOOLS"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "bild_werkzeuge":
        from . import bild_werkzeuge as _datei
    elif datei == "tabellen_werkzeuge":
        from . import tabellen_werkzeuge as _datei
    elif datei == "text_werkzeuge":
        from . import text_werkzeuge as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
