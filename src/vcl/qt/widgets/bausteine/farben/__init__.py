"""Farben der Oberfläche.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Farben von hier. Die Datei wird erst beim ersten Zugriff geladen."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "Farbe": ("grundfarben", "Farbe"),
    "ABDUNKELUNG": ("farben", "ABDUNKELUNG"),
    "BLATTSCHATTEN_DECKKRAFT_DUNKEL": ("farben", "BLATTSCHATTEN_DECKKRAFT_DUNKEL"),
    "BLATTSCHATTEN_DECKKRAFT_HELL": ("farben", "BLATTSCHATTEN_DECKKRAFT_HELL"),
    "SCHWARZ_RGB": ("farben", "SCHWARZ_RGB"),
    "GITTER_FARBE": ("farben", "GITTER_FARBE"),
    "KACHEL_GRUND": ("farben", "KACHEL_GRUND"),
    "VORGABE_MARKER": ("farben", "VORGABE_MARKER"),
    "TABELLENRAND_SCHWARZ": ("farben", "TABELLENRAND_SCHWARZ"),
    "TABELLENRAND_STANDARD": ("farben", "TABELLENRAND_STANDARD"),
    "VORGABE_WASSERZEICHEN": ("farben", "VORGABE_WASSERZEICHEN"),
    "KOPFFUSS_AUSWAHL": ("farben", "KOPFFUSS_AUSWAHL"),
    "KOPFFUSS_AUSWAHL_TEXT": ("farben", "KOPFFUSS_AUSWAHL_TEXT"),
    "KOPFFUSS_ETIKETT_GRUND": ("farben", "KOPFFUSS_ETIKETT_GRUND"),
    "KOPFFUSS_ETIKETT_RAND": ("farben", "KOPFFUSS_ETIKETT_RAND"),
    "KOPFFUSS_PILLE_TEXT": ("farben", "KOPFFUSS_PILLE_TEXT"),
    "LINEAL_HELLER_RAND": ("farben", "LINEAL_HELLER_RAND"),
    "LINEAL_HELLER_RAND_HELL": ("farben", "LINEAL_HELLER_RAND_HELL"),
    "LINEAL_HELLER_TEXT": ("farben", "LINEAL_HELLER_TEXT"),
    "KOPFFUSS_ETIKETT_TEXT": ("farben", "KOPFFUSS_ETIKETT_TEXT"),
    "KOPFFUSS_FELDGRUND": ("farben", "KOPFFUSS_FELDGRUND"),
    "KOPFFUSS_KNOPF_TEXT": ("farben", "KOPFFUSS_KNOPF_TEXT"),
    "KOPFFUSS_PAPIER": ("farben", "KOPFFUSS_PAPIER"),
    "papierfeld": ("darstellung", "papierfeld"),
    "papierleiste": ("darstellung", "papierleiste"),
    "papierpanel": ("darstellung", "papierpanel"),
    "KOPFFUSS_RAHMEN": ("farben", "KOPFFUSS_RAHMEN"),
    "KOPFFUSS_TEXT": ("farben", "KOPFFUSS_TEXT"),
    "als_karte": ("karte", "als_karte"),
    "ABSATZ_VORSCHAU_GRAU": ("farben", "ABSATZ_VORSCHAU_GRAU"), "ALPHA_VOLL": ("farben", "ALPHA_VOLL"), "AUGENSCHUTZ_PAPIER": ("farben", "AUGENSCHUTZ_PAPIER"),
    "AUTOR_FARBEN": ("farben", "AUTOR_FARBEN"), "BILDCHEN_AKZENT_DUNKEL": ("farben", "BILDCHEN_AKZENT_DUNKEL"),
    "BILDCHEN_BLATT_DUNKEL": ("farben", "BILDCHEN_BLATT_DUNKEL"), "BILDCHEN_FLAECHE_HELL": ("farben", "BILDCHEN_FLAECHE_HELL"),
    "BILDCHEN_LINIE": ("farben", "BILDCHEN_LINIE"), "BILDCHEN_RAND": ("farben", "BILDCHEN_RAND"), "BILDCHEN_STRICH_HELL": ("farben", "BILDCHEN_STRICH_HELL"),
    "BILDVORLAGE_DUNKEL": ("farben", "BILDVORLAGE_DUNKEL"), "BILDVORLAGE_HELL": ("farben", "BILDVORLAGE_HELL"),
    "DESIGN_BILDCHEN_RAND": ("farben", "DESIGN_BILDCHEN_RAND"), "DURCHSICHTIG": ("farben", "DURCHSICHTIG"), "FESTE_FARBEN": ("farben", "FESTE_FARBEN"),
    "FUSSNOTE_VIOLETT": ("farben", "FUSSNOTE_VIOLETT"), "GRAU_RGB": ("farben", "GRAU_RGB"), "GRIFF_FLAECHE": ("farben", "GRIFF_FLAECHE"),
    "HERVORHEBUNG_GELB": ("farben", "HERVORHEBUNG_GELB"), "KACHEL_RAND": ("farben", "KACHEL_RAND"), "KNOPF_SYMBOLFARBE": ("farben", "KNOPF_SYMBOLFARBE"),
    "OBJEKT_KNOPF_FLAECHE": ("farben", "OBJEKT_KNOPF_FLAECHE"), "OBJEKT_KNOPF_RAND": ("farben", "OBJEKT_KNOPF_RAND"), "PAPIERTOENE": ("farben", "PAPIERTOENE"),
    "SCHATTENANSATZ": ("farben", "SCHATTENANSATZ"), "SCHATTEN_BLATT": ("farben", "SCHATTEN_BLATT"), "SCHATTEN_KACHEL": ("farben", "SCHATTEN_KACHEL"),
    "SINNBILD_GELB": ("farben", "SINNBILD_GELB"), "SINNBILD_GELB_HELL": ("farben", "SINNBILD_GELB_HELL"), "SINNBILD_KONTUR": ("farben", "SINNBILD_KONTUR"),
    "STANDARD_FARBEN": ("farben", "STANDARD_FARBEN"), "SYMBOL_AKZENT": ("farben", "SYMBOL_AKZENT"), "SYMBOL_STRICH_DUNKEL": ("farben", "SYMBOL_STRICH_DUNKEL"),
    "SYMBOL_STRICH_HELL": ("farben", "SYMBOL_STRICH_HELL"), "TABELLE_AKZENT": ("farben", "TABELLE_AKZENT"), "TABELLE_AKZENT_FLAECHE": ("farben", "TABELLE_AKZENT_FLAECHE"),
    "TABELLE_GRIFF_RAND": ("farben", "TABELLE_GRIFF_RAND"), "TEXTOBJEKT_FUELLUNG": ("farben", "TEXTOBJEKT_FUELLUNG"), "UMBRUCH_FLAECHE": ("farben", "UMBRUCH_FLAECHE"),
    "UMBRUCH_LINIE": ("farben", "UMBRUCH_LINIE"), "UMBRUCH_LINIE_HINTER": ("farben", "UMBRUCH_LINIE_HINTER"), "VORGABE_LINIE": ("farben", "VORGABE_LINIE"),
    "VORGABE_SCHATTIERUNG": ("farben", "VORGABE_SCHATTIERUNG"), "VORGABE_SCHRIFT": ("farben", "VORGABE_SCHRIFT"), "VORGABE_WORDART": ("farben", "VORGABE_WORDART"),
    "WASSERZEICHEN_VORSCHAU": ("farben", "WASSERZEICHEN_VORSCHAU"), "WEISS_GLANZ": ("farben", "WEISS_GLANZ"), "WEISS_RGB": ("farben", "WEISS_RGB"),
    "WELLEN_FARBE": ("farben", "WELLEN_FARBE"), "WELLEN_STANDARD": ("farben", "WELLEN_STANDARD"), "WORDART_FUELLUNG": ("farben", "WORDART_FUELLUNG"),
    "anpass_griffe": ("farben", "anpass_griffe"), "anpass_setzen": ("farben", "anpass_setzen"), "eigenschaft": ("darstellung", "eigenschaft"),
    "farbflaeche": ("darstellung", "farbflaeche"), "farbknopf": ("darstellung", "farbknopf"), "form_wechseln": ("farben", "form_wechseln"),
    "grundschrift": ("darstellung", "grundschrift"), "knoten_eingabe": ("darstellung", "knoten_eingabe"),
    "knoten_zeilen_eingabe": ("darstellung", "knoten_zeilen_eingabe"), "mische": ("farben", "mische"), "objekttext_eingabe": ("darstellung", "objekttext_eingabe"),
    "rolle": ("darstellung", "rolle"), "schriftfarbe": ("darstellung", "schriftfarbe"), "stufe_mit_farbe": ("darstellung", "stufe_mit_farbe"),
    "thema_raster": ("farben", "thema_raster"), "zahlfeld_ohne_pfeilknoepfe": ("darstellung", "zahlfeld_ohne_pfeilknoepfe"),
    "zuletzt_laden": ("farben", "zuletzt_laden"), "zuletzt_merken": ("farben", "zuletzt_merken"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "farben":
        from . import farben as _datei
    elif datei == "darstellung":
        from . import darstellung as _datei
    elif datei == "grundfarben":
        from . import grundfarben as _datei
    elif datei == "karte":
        from . import karte as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
