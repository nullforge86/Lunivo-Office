"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "ErgebnisseDialog": ("ki_dialoge", "ErgebnisseDialog"),
    "KIAssistentDialog": ("ki_dialoge", "KIAssistentDialog"),
    "KIEinstellungenDialog": ("ki_dialoge", "KIEinstellungenDialog"),
    "SchnelleAktionDialog": ("ki_dialoge", "SchnelleAktionDialog"),
    "modell_felder_fuellen": ("ki_dialoge", "modell_felder_fuellen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "ki_dialoge":
        from . import ki_dialoge as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
