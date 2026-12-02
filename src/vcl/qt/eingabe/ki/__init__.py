"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "KIAktionenMixin": ("ki_aktionen", "KIAktionenMixin"),
    "KIAnfragenMixin": ("ki_anfragen", "KIAnfragenMixin"),
    "KIChatMixin": ("ki_chat", "KIChatMixin"),
    "KIDauerbetriebMixin": ("ki_dauerbetrieb", "KIDauerbetriebMixin"),
    "_Sig": ("arbeitslauf", "_Sig"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "arbeitslauf":
        from . import arbeitslauf as _datei
    elif datei == "ki_aktionen":
        from . import ki_aktionen as _datei
    elif datei == "ki_anfragen":
        from . import ki_anfragen as _datei
    elif datei == "ki_chat":
        from . import ki_chat as _datei
    elif datei == "ki_dauerbetrieb":
        from . import ki_dauerbetrieb as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
