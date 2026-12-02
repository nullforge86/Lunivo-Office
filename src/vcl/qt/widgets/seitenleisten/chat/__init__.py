"""Chat-Oberflächenbausteine."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "ChatEingabe": ("chat_eingabe", "ChatEingabe"),
    "ChatEingabeKasten": ("chat_eingabe", "ChatEingabeKasten"),
    "ChatLeerzustand": ("chat_leerzustand", "ChatLeerzustand"),
    "ChatReglerBlock": ("chat_regler", "ChatReglerBlock"),
    "FehlerKarte": ("chat_blase", "FehlerKarte"),
    "KiBlase": ("chat_blase", "KiBlase"),
    "NutzerBlase": ("chat_blase", "NutzerBlase"),
    "SymbolKnopf": ("chat_blase", "SymbolKnopf"),
    "TITEL_DOKUMENT": ("chat_blase", "TITEL_DOKUMENT"),
    "TITEL_KI": ("chat_blase", "TITEL_KI"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "chat_blase":
        from . import chat_blase as _datei
    elif datei == "chat_eingabe":
        from . import chat_eingabe as _datei
    elif datei == "chat_leerzustand":
        from . import chat_leerzustand as _datei
    elif datei == "chat_regler":
        from . import chat_regler as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
