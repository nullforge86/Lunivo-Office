"""Paket."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "DEL_STILE": ("kern_editor", "DEL_STILE"),
    "EINFUEGE_MODI": ("kern_editor", "EINFUEGE_MODI"),
    "FreieBilderKnoepfeMixin": ("freie_bilder_knoepfe", "FreieBilderKnoepfeMixin"),
    "INS_STILE": ("kern_editor", "INS_STILE"),
    "KernEditor": ("kern_editor", "KernEditor"),
    "STYLES": ("kern_editor", "STYLES"),
    "aktiv": ("freiform_bedienung", "aktiv"),
    "bearbeiten_starten": ("objekt_texteingabe", "bearbeiten_starten"),
    "beenden": ("freiform_bedienung", "beenden"),
    "starten": ("freiform_bedienung", "starten"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "freie_bilder_knoepfe":
        from . import freie_bilder_knoepfe as _datei
    elif datei == "freiform_bedienung":
        from . import freiform_bedienung as _datei
    elif datei == "kern_editor":
        from . import kern_editor as _datei
    elif datei == "objekt_texteingabe":
        from . import objekt_texteingabe as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
