"""Anbindung der Oberfläche an ``core.objekte.formen.formen_daten`` über ``framework.anbindung.formen_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from framework.anbindung import (muster_an as _fw_muster_an, form_daten_setzen as _fw_form_daten_setzen, verknuepfbar as _fw_verknuepfbar,
    gruppe_masse as _fw_gruppe_masse, standard as _fw_standard, vorlagen_aus_formen_daten, form_daten as _fw_form_daten,
    fo_schluessel as _fw_fo_schluessel, kette_glieder as _fw_kette_glieder)
from writer.werte import eigene_kopie


def gruppe_masse(kinder: list[dict]) -> tuple[float, float]:
    """Breite und Höhe einer Formgruppe im Text, vom Kern."""
    b, h = _fw_gruppe_masse(tuple(dict(k) for k in kinder))
    return float(b), float(h)


@cache
def standard():
    """Liefert standard als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_standard())


@cache
def vorlagen():
    """Liefert vorlagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorlagen_aus_formen_daten())


def form_daten(o: Mapping, breite: float, hoehe: float) -> Mapping:
    """Formdaten aus Angaben und Maßen."""
    return eigene_kopie(_fw_form_daten(o, breite, hoehe))


@cache
def fo_schluessel():
    """Felder der Formbefehle → Schlüssel der Angabe des Objekts."""
    return eigene_kopie(_fw_fo_schluessel())


def muster_an(schluessel: str, x: int, y: int) -> bool:
    """Ist das Bildelement (x, y) der 8 × 8-Kachel des Musters in der Musterfarbe?"""
    return _fw_muster_an(schluessel, x, y)


def form_daten_setzen(d: dict, k: str, v) -> None:
    """Bei einer Form: Farben der Form selbst in die Formdaten ``d`` schreiben, kein Kasten ums Bild."""
    schluessel, wert = _fw_form_daten_setzen(k, v)
    d[schluessel] = wert


def kette_glieder(k, a, nach_id: dict) -> list:
    """Alle Felder einer Kette verknüpfter Textfelder ab ``(k, a)`` in Reihenfolge."""
    return list(_fw_kette_glieder(k, a, nach_id))


def verknuepfbar(felder: dict, von_key: tuple, nach_key: tuple):
    """(Daten von ``von``, Daten von ``nach``) als Kopien mit Kennung, wenn die Verknüpfung erlaubt ist; sonst None."""
    return _fw_verknuepfbar(felder, von_key, nach_key)
