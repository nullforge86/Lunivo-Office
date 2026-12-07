"""Anbindung an ``core.text.feldanweisung``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations


import core.text as _k
from framework.schnittstellen.datentypen import fest


def ohne_schalter(anweisung: str) -> str:
    """Feldanweisung ohne Schalter."""
    return fest(_k.ohne_schalter(anweisung))
