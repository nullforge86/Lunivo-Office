"""Gerüst der Oberfläche: Raster, Reihen und Spalten, Fensterstapel.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier. Die Dateien werden erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Kachelraster": ("kachelraster", "Kachelraster"),
    "ausfuehren": ("fenster_stapel", "ausfuehren"),
    "reihe": ("rollen", "reihe"),
    "spalte": ("rollen", "spalte"),
    "EinklappGruppe": ("einklappgruppe", "EinklappGruppe"),
    "EinzelOffen": ("abschnitt_gruppe", "EinzelOffen"),
    "FLACHE_REITER": ("zusatz_panel", "FLACHE_REITER"),
    "NamenFilter": ("zugaenglichkeit", "NamenFilter"),
    "PANEL_INHALT_RAND": ("panel_rahmen", "PANEL_INHALT_RAND"),
    "PanelFaehig": ("zusatz_panel", "PanelFaehig"),
    "PanelRahmen": ("panel_rahmen", "PanelRahmen"),
    "Werkbank": ("werkbank", "Werkbank"),
    "ZusatzPanel": ("zusatz_panel", "ZusatzPanel"),
    "ZweiSpalter": ("spalten", "ZweiSpalter"),
    "anmelden": ("module", "anmelden"),
    "anwenden": ("rollen", "anwenden"),
    "ausfuehren_im_stapel": ("zusatz_panel", "ausfuehren_im_stapel"),
    "ausfuehren_in": ("zusatz_panel", "ausfuehren_in"),
    "befehlsseite_befehlsseite": ("befehlsseite", "befehlsseite"),
    "gruppenkopf": ("befehlsseite", "gruppenkopf"),
    "inhaltsseite": ("befehlsseite", "inhaltsseite"),
    "leiste_fuer": ("zusatz_panel", "leiste_fuer"),
    "liste": ("module", "liste"),
    "panel_kopf": ("panel_rahmen", "panel_kopf"),
    "raender": ("rollen", "raender"),
    "rollflaeche": ("panel_rahmen", "rollflaeche"),
    "seitenrahmen": ("befehlsseite", "seitenrahmen"),
    "zeige_unter": ("fenster_stapel", "zeige_unter"),
    "zurueck_knopf": ("befehlsseite", "zurueck_knopf"),
    "zusatz_knopf": ("zusatz_panel", "zusatz_knopf"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "kachelraster":
        from . import kachelraster as _datei
    elif datei == "fenster_stapel":
        from . import fenster_stapel as _datei
    elif datei == "rollen":
        from . import rollen as _datei
    elif datei == "einklappgruppe":
        from . import einklappgruppe as _datei
    elif datei == "abschnitt_gruppe":
        from . import abschnitt_gruppe as _datei
    elif datei == "zusatz_panel":
        from . import zusatz_panel as _datei
    elif datei == "zugaenglichkeit":
        from . import zugaenglichkeit as _datei
    elif datei == "panel_rahmen":
        from . import panel_rahmen as _datei
    elif datei == "werkbank":
        from . import werkbank as _datei
    elif datei == "spalten":
        from . import spalten as _datei
    elif datei == "module":
        from . import module as _datei
    elif datei == "befehlsseite":
        from . import befehlsseite as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
