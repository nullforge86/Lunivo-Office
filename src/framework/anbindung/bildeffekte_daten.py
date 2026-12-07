"""Anbindung an ``core.formatierung.effekte.bildeffekte_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from core.formatierung.effekte import PX_PT, dreht as _k_dreht, hat_abschluss as _k_hat_abschluss, tiefe_richtung as _k_tiefe_richtung
from framework.schnittstellen.datentypen import fest


@cache
def px_pt() -> float:
    """Umrechnung von Pixel in Punkt."""
    return fest(PX_PT)


def hat_abschluss(fx: Mapping | None) -> bool:
    """Wahr, wenn die Effekte einen Abschluss enthalten."""
    return fest(_k_hat_abschluss(fx))


def tiefe_richtung(dreh: Mapping | None) -> tuple[float, float]:
    """Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben."""
    return fest(_k_tiefe_richtung(dreh))


def dreht(dreh: Mapping | None) -> bool:
    """Dreht die 3D-Drehung das Bild tatsächlich (ein Winkel ungleich 0)?"""
    return _k_dreht(dreh)
