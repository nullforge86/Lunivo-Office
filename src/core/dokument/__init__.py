"""Dokumentenmodell ohne Qt.

Maßgeblich ist das Modell aus ``dokument.py`` (``Dokument``, ``Absatz``, ``Lauf`` …); ein zweites Modell gibt es nicht. ``values.py`` hält Wertetypen (Farben,
Längen, Pinsel), die Leser beim Umrechnen von Stilangaben benutzen.
"""
from core.dokument.dokument import Absatz, Abschnitt, Auswahl, Dokument, Formatvorlage, FreiesObjekt, InlineObjekt, Kommentar, Lauf, ListenDefinition, ListenEbene, Note, Position, Rahmen, Tabelle, Zelle, AUFZAEHLUNGEN, LISTEN_EBENEN, OBJEKT_ARTEN, UMBRUCH_ARTEN, WIEDERHOLUNGEN, ZAHLENARTEN, absaetze_in, format_an, neues_dokument, normalisiere, teile
from core.dokument.formate import FormatFehler, pruefe, verschmelze
from core.dokument.pruefung import pruefe_dokument
from core.dokument.serialisierung import dokument_aus_daten, dokument_zu_daten
from core.dokument.values import Brush, Color, GradientBrush, Length, LineSpacing, Pen, PropertyValue, RowHeight, TabStop, TextureBrush

__all__ = ["absaetze_in", "teile", "Absatz", "Abschnitt", "Auswahl", "Dokument", "FormatFehler", "Formatvorlage", "FreiesObjekt", "InlineObjekt", "Kommentar", "Lauf",
           "ListenDefinition", "ListenEbene", "Note", "Position", "Rahmen", "Tabelle", "Zelle", "dokument_aus_daten", "dokument_zu_daten",
           "neues_dokument", "normalisiere", "pruefe_dokument", "IOReport", "hinweis_erhalten",
           "OBJEKT_ARTEN", "UMBRUCH_ARTEN", "WIEDERHOLUNGEN", "ZAHLENARTEN", "format_an", "pruefe", "verschmelze", "MUSTER", "schrift_ordner", "ressourcen", "AUTOR_FARBEN",
           "patt_von_schluessel", "schluessel_von_patt",
           "BESCHRIFTUNGEN", "form_kasten", "form_knopf", "form_textfeld", "kasten_ziel", "orte_anmelden", "vorlagenordner",
           "Brush", "Color", "GradientBrush", "Length", "LineSpacing", "Pen", "PropertyValue", "RowHeight", "TabStop", "TextureBrush",
           "GEHE_ZU_EINGABE", "GEHE_ZU_ELEMENTE", "gehe_zu_positionen", "gehe_zu_springen", "gehe_zu_ziel",
           "ANGABE_FELDER", "angabe_von", "felder_aus_angabe",
           "AUFZAEHLUNGEN", "LISTEN_EBENEN", "KI_AUTOR", "kommentar_farbe", "roemisch", "vorlagen_muster", "vorlagen_rubriken", "ohne_schalter"]

# Erst beim ersten Zugriff geladen: „Gehe zu“ braucht Verweise und Verzeichnisse, die ihrerseits das Dokumentenmodell laden.
_SPAET: dict[str, tuple[str, str]] = {"GEHE_ZU_EINGABE": ("gehe_zu", "EINGABE"), "GEHE_ZU_ELEMENTE": ("gehe_zu", "ELEMENTE"),
                                      "gehe_zu_positionen": ("gehe_zu", "positionen"), "gehe_zu_springen": ("gehe_zu", "springen"),
                                      "gehe_zu_ziel": ("gehe_zu", "ziel"), "ANGABE_FELDER": ("objekt_angabe", "ANGABE_FELDER"),
                                      "angabe_von": ("objekt_angabe", "angabe_von"), "felder_aus_angabe": ("objekt_angabe", "felder_aus_angabe"),
                                      "KI_AUTOR": ("zusatz", "KI_AUTOR"), "kommentar_farbe": ("zusatz", "kommentar_farbe"), "roemisch": ("zusatz", "roemisch"),
                                      "vorlagen_muster": ("vorlagen", "muster"), "vorlagen_rubriken": ("vorlagen", "rubriken"),
                                      "ohne_schalter": ("felder_text_kern", "_ohne_schalter"),
                                      "DocumentIOError": ("bericht", "DocumentIOError"), "IOReport": ("bericht", "IOReport"), "PasswortNoetig": ("bericht", "PasswortNoetig"), "geruest_schreiben": ("vorlagen", "geruest_schreiben"), "gehe_zu_stellen": ("gehe_zu", "_stellen"), "gehe_zu_tabellen": ("gehe_zu", "_tabellen"), "bloecke_aus_daten": ("serialisierung", "bloecke_aus_daten"), "bloecke_zu_daten": ("serialisierung", "bloecke_zu_daten"),
                                      "hinweis_erhalten": ("kompatibilitaet", "hinweis_erhalten"),
                                      "MUSTER": ("musterschluessel", "MUSTER"), "schrift_ordner": ("orte", "schrift_ordner"), "ressourcen": ("orte", "ressourcen"),
                                      "AUTOR_FARBEN": ("zusatz", "AUTOR_FARBEN"),
                                      "patt_von_schluessel": ("musterschluessel", "patt_von_schluessel"),
                                      "schluessel_von_patt": ("musterschluessel", "schluessel_von_patt"),
                                      "BESCHRIFTUNGEN": ("zusatz", "BESCHRIFTUNGEN"), "form_kasten": ("formularfelder", "form_kasten"),
                                      "form_knopf": ("formularfelder", "form_knopf"), "form_textfeld": ("formularfelder", "form_textfeld"),
                                      "kasten_ziel": ("formularfelder", "kasten_ziel"), "orte_anmelden": ("orte", "anmelden"),
                                      "vorlagenordner": ("vorlagen", "vorlagenordner")}


def __getattr__(name: str):
    datei, original = _SPAET.get(name, (None, None))
    if datei == "gehe_zu":
        from . import gehe_zu as _datei
    elif datei == "objekt_angabe":
        from . import objekt_angabe as _datei
    elif datei == "zusatz":
        from . import zusatz as _datei
    elif datei == "vorlagen":
        from . import vorlagen as _datei
    elif datei == "felder_text_kern":
        from . import felder_text_kern as _datei
    elif datei == "bericht":
        from . import bericht as _datei
    elif datei == "serialisierung":
        from . import serialisierung as _datei
    elif datei == "kompatibilitaet":
        from . import kompatibilitaet as _datei
    elif datei == "musterschluessel":
        from . import musterschluessel as _datei
    elif datei == "orte":
        from . import orte as _datei
    elif datei == "formularfelder":
        from . import formularfelder as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert
