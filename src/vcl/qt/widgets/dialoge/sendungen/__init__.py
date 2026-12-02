"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "EmpfaengerDialog": ("empfaenger_dialog", "EmpfaengerDialog"),
    "EtikettenDialog": ("etiketten_dialog", "EtikettenDialog"),
    "FeldDialog": ("feld_dialog", "FeldDialog"),
    "RegelDialog": ("regel_dialog", "RegelDialog"),
    "SeriendruckDialog": ("seriendruck_dialog", "SeriendruckDialog"),
    "UmschlagDialog": ("umschlag_dialog", "UmschlagDialog"),
    "ZuordnenDialog": ("zuordnen_dialog", "ZuordnenDialog"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "empfaenger_dialog":
        from . import empfaenger_dialog as _datei
    elif datei == "etiketten_dialog":
        from . import etiketten_dialog as _datei
    elif datei == "feld_dialog":
        from . import feld_dialog as _datei
    elif datei == "regel_dialog":
        from . import regel_dialog as _datei
    elif datei == "seriendruck_dialog":
        from . import seriendruck_dialog as _datei
    elif datei == "umschlag_dialog":
        from . import umschlag_dialog as _datei
    elif datei == "zuordnen_dialog":
        from . import zuordnen_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
