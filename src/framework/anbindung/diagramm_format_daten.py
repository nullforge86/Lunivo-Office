"""Anbindung an ``core.diagramme.formatierung.diagramm_format_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

import core.diagramme.formatierung as _k
from framework.schnittstellen.datentypen import fest


@cache
def fx_nur_hinter() -> tuple[str, str, str, str]:
    """Effekte, die nur hinter dem Element gezeichnet werden."""
    return fest(_k.FX_NUR_HINTER)


@cache
def fx_schluessel() -> tuple[str, ...]:
    """Schlüssel aller Effekte."""
    return fest(_k.FX_SCHLUESSEL)


@cache
def px_pt() -> float:
    """Umrechnung von Pixel in Punkt."""
    return fest(_k.PX_PT)


def effekt_von(t: Mapping | None) -> Mapping:
    """Effekte aus dem Textformat."""
    return fest(_k.effekt_von(t))


def feld_von(t: Mapping | None, teil: str | None = None) -> Mapping:
    """Das Textfeld eines Teils mit Vorgaben; ``teil="titel"`` belegt die Ränder vor (``RAENDER_TITEL``), alle anderen Teile bleiben bei 0."""
    return fest(_k.feld_von(t, teil))


def fuell_dict(f: str | Mapping | None) -> Mapping | None:
    """Die Füllung als Wörterbuch (dasselbe Wörterbuch, wenn schon eines übergeben ist); None bei Automatisch und bei „Keine Füllung“."""
    return _k.fuell_dict(f)


def linie_keine(linie: str | Mapping | None) -> bool:
    """Wahr, wenn ausdrücklich keine Linie gewählt ist."""
    return _k.linie_keine(linie)
