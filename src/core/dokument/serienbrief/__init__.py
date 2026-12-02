"""Sendungen auf dem Dokumentmodell: Serienbrief, Umschlag, Etiketten und die Seriendruckfelder im Text.

Tür des Pakets ``core.dokument.serienbrief``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "ETIKETTEN": ("etiketten", "ETIKETTEN"),
    "NAECHSTER": ("konstanten", "NAECHSTER"),
    "UMSCHLAEGE": ("umschlag", "UMSCHLAEGE"),
    "adressblock_einfuegen": ("serienfelder", "adressblock_einfuegen"),
    "brief_fuer": ("serienbrief", "brief_fuer"),
    "etiketten_erstellen": ("etiketten", "etiketten_erstellen"),
    "feld_einfuegen": ("serienfelder", "feld_einfuegen"),
    "felder_hervorheben": ("serienfelder", "felder_hervorheben"),
    "felder_im_text": ("serienfelder", "felder_im_text"),
    "gruppen": ("serienbrief", "gruppen"),
    "naechster_einfuegen": ("serienfelder", "naechster_einfuegen"),
    "regel_einfuegen": ("serienfelder", "regel_einfuegen"),
    "serienbrief_erzeugen": ("serienbrief", "serienbrief_erzeugen"),
    "umschlag_erstellen": ("umschlag", "umschlag_erstellen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "etiketten":
        from . import etiketten as _datei
    elif datei == "konstanten":
        from . import konstanten as _datei
    elif datei == "serienbrief":
        from . import serienbrief as _datei
    elif datei == "serienfelder":
        from . import serienfelder as _datei
    elif datei == "umschlag":
        from . import umschlag as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
