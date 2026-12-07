"""Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.wordartobjekt`` über ``framework.anbindung.wordartobjekt``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import cache

from framework.anbindung import (zeichen_schluessel as _fw_zeichen_schluessel, anzeige_laeufe as _fw_anzeige_laeufe, laeufe_text as _fw_laeufe_text,
    zeilen_laeufe as _fw_zeilen_laeufe)
from writer.werte import eigene_kopie


@cache
def zeichen_schluessel():
    """Liefert zeichen schluessel als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_zeichen_schluessel())


def anzeige_laeufe(d: Mapping) -> Sequence[Mapping]:
    """Die Läufe, die das Objekt zeigt: ``[{"t": Text, <Zeichenschlüssel>…}]`` (Schlüssel, die fehlen, gelten für das ganze Objekt)."""
    return eigene_kopie(_fw_anzeige_laeufe(d))


def laeufe_text(laeufe: Sequence[Mapping]) -> str:
    """Liefert laeufe text als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_laeufe_text(laeufe))


def zeilen_laeufe(laeufe: Sequence[Mapping]) -> Sequence[Sequence[Mapping]]:
    """Läufe in Zeilen (Absätze) teilen."""
    return eigene_kopie(_fw_zeilen_laeufe(laeufe))
