"""Dokumentenmodell ohne Qt.

Maßgeblich ist das Modell aus ``dokument.py`` (``Dokument``, ``Absatz``, ``Lauf`` …); ein zweites Modell gibt es nicht. ``values.py`` hält Wertetypen (Farben,
Längen, Pinsel), die Leser beim Umrechnen von Stilangaben benutzen."""
from __future__ import annotations

from .dokument import (ABSCHNITT_BEGINN, AUFZAEHLUNGEN, Absatz, Abschnitt, Auswahl, Dokument, Formatvorlage, FreiesObjekt, InlineObjekt, Kommentar,
    LISTEN_EBENEN, Lauf, ListenDefinition, ListenEbene, Note, OBJEKT_ARTEN, Position, Rahmen, Tabelle, UMBRUCH_ARTEN, WIEDERHOLUNGEN, ZAHLENARTEN,
    Zelle, absaetze_in, format_an, neues_dokument, normalisiere, teile)

__all__ = ["ABSCHNITT_BEGINN", "AUFZAEHLUNGEN", "Absatz", "Abschnitt", "Auswahl", "Dokument", "Formatvorlage", "FreiesObjekt", "InlineObjekt",
           "Kommentar", "LISTEN_EBENEN", "Lauf", "ListenDefinition", "ListenEbene", "Note", "OBJEKT_ARTEN", "Position", "Rahmen", "Tabelle",
           "UMBRUCH_ARTEN", "WIEDERHOLUNGEN", "ZAHLENARTEN", "Zelle", "absaetze_in", "format_an", "neues_dokument", "normalisiere", "teile"]
