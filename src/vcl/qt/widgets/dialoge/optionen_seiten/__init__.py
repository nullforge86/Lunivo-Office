"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AnsichtSeiten": ("ansicht", "AnsichtSeiten"),
    "BefehleSeiten": ("befehle", "BefehleSeiten"),
    "DateiSeiten": ("datei", "DateiSeiten"),
    "LesenSeiten": ("lesen", "LesenSeiten"),
    "LunivoSeiten": ("lunivo", "LunivoSeiten"),
    "NameKiSeiten": ("name_ki", "NameKiSeiten"),
    "erklaerung": ("gemeinsam", "erklaerung"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "ansicht":
        from . import ansicht as _datei
    elif datei == "befehle":
        from . import befehle as _datei
    elif datei == "datei":
        from . import datei as _datei
    elif datei == "gemeinsam":
        from . import gemeinsam as _datei
    elif datei == "lesen":
        from . import lesen as _datei
    elif datei == "lunivo":
        from . import lunivo as _datei
    elif datei == "name_ki":
        from . import name_ki as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
