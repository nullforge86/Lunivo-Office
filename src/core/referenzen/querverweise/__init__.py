"""Tür des Pakets ``core.referenzen.querverweise``: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Eintrag": ("indexeintrag", "Eintrag"),
    "VERWEISTYPEN": ("querverweis", "VERWEISTYPEN"),
    "aus_text": ("indexeintrag", "aus_text"),
    "index_eintragen": ("stichwort", "index_eintragen"),
    "lesezeichen_gehe": ("textmarke", "lesezeichen_gehe"),
    "lesezeichen_liste": ("textmarke", "lesezeichen_liste"),
    "lesezeichen_loeschen": ("textmarke", "lesezeichen_loeschen"),
    "lesezeichen_name_gueltig": ("textmarke", "lesezeichen_name_gueltig"),
    "lesezeichen_setzen": ("textmarke", "lesezeichen_setzen"),
    "marke_sichern": ("querverweis", "marke_sichern"),
    "querverweis_einfuegen": ("querverweis", "querverweis_einfuegen"),
    "querverweis_ziele": ("querverweis", "querverweis_ziele"),
    "verweisen_auf": ("querverweis", "verweisen_auf"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "indexeintrag":
        from . import indexeintrag as _datei
    elif datei == "textmarke":
        from . import textmarke as _datei
    elif datei == "querverweis":
        from . import querverweis as _datei
    elif datei == "stichwort":
        from . import stichwort as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
