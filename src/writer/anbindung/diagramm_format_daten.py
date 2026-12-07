"""Anbindung der Oberfläche an ``core.diagramme.formatierung.diagramm_format_daten`` über ``framework.anbindung.diagramm_format_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from framework.anbindung import (fuell_dict as _fw_fuell_dict, linie_keine as _fw_linie_keine, fx_nur_hinter as _fw_fx_nur_hinter, fx_schluessel as _fw_fx_schluessel,
    px_pt_aus_diagramm_format_daten, effekt_von as _fw_effekt_von, feld_von as _fw_feld_von)
from writer.werte import eigene_kopie


@cache
def fx_nur_hinter():
    """Liefert fx nur hinter als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_fx_nur_hinter())


@cache
def fx_schluessel():
    """Liefert fx schluessel als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_fx_schluessel())


@cache
def px_pt():
    """Liefert px pt als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(px_pt_aus_diagramm_format_daten())


def effekt_von(t: Mapping | None) -> Mapping:
    """Liefert effekt von als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_effekt_von(t))


def feld_von(t: Mapping | None, teil: str | None = None) -> Mapping:
    """Das Textfeld eines Teils mit Vorgaben; ``teil="titel"`` belegt die Ränder vor (``RAENDER_TITEL``), alle anderen Teile bleiben bei 0."""
    return eigene_kopie(_fw_feld_von(t, teil))


def fuell_dict(f):
    """Die Füllung als Wörterbuch (dasselbe Wörterbuch, wenn schon eines übergeben ist); None bei Automatisch und bei „Keine Füllung“."""
    return _fw_fuell_dict(f)


def linie_keine(linie) -> bool:
    """Wahr, wenn ausdrücklich keine Linie gewählt ist."""
    return _fw_linie_keine(linie)
