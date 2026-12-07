"""Anbindung der Oberfläche an ``core.formatierung.effekte.bildeffekte_daten`` über ``framework.anbindung.bildeffekte_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from framework.anbindung import (dreht as _fw_dreht, px_pt_aus_bildeffekte_daten, hat_abschluss as _fw_hat_abschluss, tiefe_richtung as _fw_tiefe_richtung)
from writer.werte import eigene_kopie


@cache
def px_pt():
    """Liefert px pt als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(px_pt_aus_bildeffekte_daten())


def hat_abschluss(fx: Mapping | None) -> bool:
    """Liefert hat abschluss als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_hat_abschluss(fx))


def tiefe_richtung(dreh: Mapping | None) -> tuple[float, float]:
    """Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben."""
    return eigene_kopie(_fw_tiefe_richtung(dreh))


def dreht(dreh: dict | None) -> bool:
    """Dreht die 3D-Drehung das Bild tatsächlich (ein Winkel ungleich 0)?"""
    return _fw_dreht(dreh)
