"""Anbindung der Oberfläche an ``core.diagramme.formatierung.diagramm_stile_modell`` über ``framework.anbindung.diagramm_stile_modell``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import cache

from framework.anbindung import stile_aus_diagramm_stile_modell, stil_extra as _fw_stil_extra, stile_liste as _fw_stile_liste
from writer.werte import eigene_kopie


@cache
def stile():
    """Liefert stile als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(stile_aus_diagramm_stile_modell())


@cache
def stil_extra():
    """Liefert stil extra als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_stil_extra())


def stile_liste() -> Sequence[Mapping]:
    """Alle Formatvorlagen (Diagrammstile) für die Galerie: {nr, name, grund, schrift, raster, **Zusätze}."""
    return eigene_kopie(_fw_stile_liste())
