"""Filter XLSX: ein einfaches Tabellenblatt schreiben und lesen (Austausch kleiner Datentabellen mit einem Tabellenprogramm).

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "XlsxFehler": ("tabellenblatt", "XlsxFehler"),
    "tabelle_lesen": ("tabellenblatt", "tabelle_lesen"),
    "tabelle_schreiben": ("tabellenblatt", "tabelle_schreiben"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "tabellenblatt":
        from . import tabellenblatt as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
