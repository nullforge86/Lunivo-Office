"""Anbindung der Oberfläche an ``core.objekte.textfelder.modell.frei_objekt_text_daten`` über ``framework.anbindung.frei_objekt_text_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import cache

from framework.anbindung import (gedreht as _fw_gedreht, arten as _fw_arten, form_standard as _fw_form_standard, standard_mass as _fw_standard_mass,
    textfeld_fuell as _fw_textfeld_fuell, textfeld_rand as _fw_textfeld_rand, text_arten as _fw_text_arten, laeufe_ab as _fw_laeufe_ab,
    laeufe_zusammen as _fw_laeufe_zusammen, laeufe_formatieren as _fw_laeufe_formatieren, ss as _fw_ss)
from writer.werte import eigene_kopie


@cache
def arten():
    """Liefert arten als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_arten())


@cache
def form_standard():
    """Liefert form standard als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_form_standard())


@cache
def standard_mass():
    """Liefert standard mass als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_standard_mass())


@cache
def textfeld_fuell():
    """Liefert textfeld fuell als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_textfeld_fuell())


@cache
def textfeld_rand():
    """Liefert textfeld rand als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_textfeld_rand())


@cache
def text_arten():
    """Liefert text arten als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_text_arten())


def laeufe_ab(laeufe: Sequence[Mapping], von: int, bis: int | None = None) -> Sequence[Mapping]:
    """Der Ausschnitt ``[von, bis)`` des Gesamttextes mit seinen Formaten."""
    return eigene_kopie(_fw_laeufe_ab(laeufe, von, bis))


def laeufe_zusammen(laeufe: Sequence[Mapping]) -> Sequence[Mapping]:
    """Benachbarte Läufe mit gleichem Format zu einem verbinden (leere fallen weg)."""
    return eigene_kopie(_fw_laeufe_zusammen(laeufe))


def laeufe_formatieren(laeufe: Sequence[Mapping], von: int, bis: int, aenderung: Mapping) -> Sequence[Mapping]:
    """Zeichenformat auf den Ausschnitt ``[von, bis)`` des Gesamttextes legen (rechnet der Kern); ``None`` streicht die Angabe aus den Läufen."""
    return eigene_kopie(_fw_laeufe_formatieren(laeufe, von, bis, aenderung))


@cache
def ss():
    """Faktor, in dem Objekte gezeichnet werden (doppelte Auflösung: scharf auch bei Zoom)."""
    return eigene_kopie(_fw_ss())


def gedreht(richtung: str | None) -> bool:
    """Läuft der Text nicht waagerecht?"""
    return _fw_gedreht(richtung)
