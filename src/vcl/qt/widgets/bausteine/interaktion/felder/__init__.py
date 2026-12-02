"""Wiederverwendbare Bedienelemente.

Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier. Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AKTIV": ("pipette", "AKTIV"),
    "AngepassteReiter": ("angepasste_reiter", "AngepassteReiter"),
    "AssistentenListe": ("assistenten_liste", "AssistentenListe"),
    "AuswahlBereich": ("auswahl_bereich", "AuswahlBereich"),
    "AuswahlListe": ("auswahl_liste", "AuswahlListe"),
    "CHIP_B": ("schalter", "CHIP_B"),
    "CHIP_H": ("schalter", "CHIP_H"),
    "EINHEITEN": ("mass_feld", "EINHEITEN"),
    "EinheitFeld": ("mass_feld", "EinheitFeld"),
    "FELDHOEHE": ("formular_gitter", "FELDHOEHE"),
    "FarbenDialog": ("farben_dialog", "FarbenDialog"),
    "FlacheReiterLeiste": ("flache_reiter_leiste", "FlacheReiterLeiste"),
    "FlussLayout": ("fluss_layout", "FlussLayout"),
    "FormularGitter": ("formular_gitter", "FormularGitter"),
    "HAUPT": ("flache_reiter_leiste", "HAUPT"),
    "KachelFeld": ("kachel_feld", "KachelFeld"),
    "KartenRaster": ("karten_raster", "KartenRaster"),
    "KippSchalter": ("schalter", "KippSchalter"),
    "ListenLeiste": ("listen_leiste", "ListenLeiste"),
    "MassSpin": ("mass_feld", "MassSpin"),
    "SchiebeFeld": ("schiebe_feld", "SchiebeFeld"),
    "SchrittFeld": ("schiebe_feld", "SchrittFeld"),
    "UeberlaufLeiste": ("ueberlauf_leiste", "UeberlaufLeiste"),
    "UmbruchSchalter": ("formular_gitter", "UmbruchSchalter"),
    "WinkelFeld": ("winkel_feld", "WinkelFeld"),
    "_PT_MM": ("mass_feld", "_PT_MM"),
    "abschnittsband": ("formular_gitter", "abschnittsband"),
    "abschnittstitel": ("formular_gitter", "abschnittstitel"),
    "abstand_unter_reiter": ("flache_reiter_leiste", "abstand_unter_reiter"),
    "alle_flach": ("flache_reiter_leiste", "alle_flach"),
    "einheit": ("mass_feld", "einheit"),
    "farbe_vom_bildschirm": ("pipette", "farbe_vom_bildschirm"),
    "felder_angleichen": ("formular_gitter", "felder_angleichen"),
    "gruppe": ("formular_gitter", "gruppe"),
    "kachel_gitter": ("karten_raster", "kachel_gitter"),
    "kacheln_legen": ("karten_raster", "kacheln_legen"),
    "kurze_gruppen_ins_raster": ("karten_raster", "kurze_gruppen_ins_raster"),
    "mittig": ("formular_gitter", "mittig"),
    "reiter_knopf_stil": ("formular_gitter", "reiter_knopf_stil"),
    "schalter_an_stil": ("schalter", "schalter_an_stil"),
    "schalter_aus_stil": ("schalter", "schalter_aus_stil"),
    "set_einheit": ("mass_feld", "set_einheit"),
    "spin": ("mass_feld", "spin"),
    "tabellen_gitter": ("formular_gitter", "tabellen_gitter"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "pipette":
        from . import pipette as _datei
    elif datei == "angepasste_reiter":
        from . import angepasste_reiter as _datei
    elif datei == "assistenten_liste":
        from . import assistenten_liste as _datei
    elif datei == "auswahl_bereich":
        from . import auswahl_bereich as _datei
    elif datei == "auswahl_liste":
        from . import auswahl_liste as _datei
    elif datei == "schalter":
        from . import schalter as _datei
    elif datei == "mass_feld":
        from . import mass_feld as _datei
    elif datei == "formular_gitter":
        from . import formular_gitter as _datei
    elif datei == "farben_dialog":
        from . import farben_dialog as _datei
    elif datei == "flache_reiter_leiste":
        from . import flache_reiter_leiste as _datei
    elif datei == "fluss_layout":
        from . import fluss_layout as _datei
    elif datei == "kachel_feld":
        from . import kachel_feld as _datei
    elif datei == "karten_raster":
        from . import karten_raster as _datei
    elif datei == "listen_leiste":
        from . import listen_leiste as _datei
    elif datei == "schiebe_feld":
        from . import schiebe_feld as _datei
    elif datei == "ueberlauf_leiste":
        from . import ueberlauf_leiste as _datei
    elif datei == "winkel_feld":
        from . import winkel_feld as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
