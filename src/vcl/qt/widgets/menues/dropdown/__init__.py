"""Dropdown- und Menübausteine.

Tür des Pakets: Aufrufer außerhalb importieren ``MenueListe`` von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Auswahlfeld": ("auswahlfeld", "Auswahlfeld"),
    "DropdownKnopf": ("dropdown_knopf", "DropdownKnopf"),
    "DropdownTaste": ("dropdown_knopf", "DropdownTaste"),
    "GalerieAuswahl": ("galerie_auswahl", "GalerieAuswahl"),
    "KopfDropdown": ("kopf_dropdown", "KopfDropdown"),
    "KopfMenueMixin": ("kopf_menue_mixin", "KopfMenueMixin"),
    "MenueListe": ("menue_liste", "MenueListe"),
    "MenueTafel": ("menue_tafel", "MenueTafel"),
    "Schriftauswahl": ("schriftauswahl", "Schriftauswahl"),
    "TeilMenueKnopf": ("teil_menue", "TeilMenueKnopf"),
    "TextKopfMenueMixin": ("text_kopf_menue_mixin", "TextKopfMenueMixin"),
    "VoreinstellungMenue": ("voreinstellung_menue", "VoreinstellungMenue"),
    "keine_zeile": ("kopf_dropdown", "keine_zeile"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "menue_liste":
        from . import menue_liste as _datei
    elif datei == "voreinstellung_menue":
        from . import voreinstellung_menue as _datei
    elif datei == "auswahlfeld":
        from . import auswahlfeld as _datei
    elif datei == "dropdown_knopf":
        from . import dropdown_knopf as _datei
    elif datei == "galerie_auswahl":
        from . import galerie_auswahl as _datei
    elif datei == "kopf_dropdown":
        from . import kopf_dropdown as _datei
    elif datei == "kopf_menue_mixin":
        from . import kopf_menue_mixin as _datei
    elif datei == "menue_tafel":
        from . import menue_tafel as _datei
    elif datei == "schriftauswahl":
        from . import schriftauswahl as _datei
    elif datei == "teil_menue":
        from . import teil_menue as _datei
    elif datei == "text_kopf_menue_mixin":
        from . import text_kopf_menue_mixin as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
