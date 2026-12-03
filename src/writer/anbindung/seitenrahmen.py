"""Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.seite.seitenrahmen`` über ``framework.anbindung.seitenrahmen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping

from framework.anbindung import abstaende_pt as _fw_abstaende_pt
from writer.werte import eigene_kopie


def abstaende_pt(b: Mapping) -> tuple[float, float, float, float]:
    """(oben, unten, links, rechts) in pt."""
    return eigene_kopie(_fw_abstaende_pt(b))
