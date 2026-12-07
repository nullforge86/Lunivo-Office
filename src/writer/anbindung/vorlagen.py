"""Anbindung der Oberfläche an ``core.formatvorlagen.seiten.geruest_vorlagen`` über ``framework.anbindung.vorlagen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from framework.anbindung import muster_aus_vorlagen, rubriken as _fw_rubriken
from writer.werte import eigene_kopie


def muster() -> Sequence[Mapping]:
    """Liefert muster als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(muster_aus_vorlagen())


def rubriken(ordner: str) -> tuple[Mapping[str, Sequence[str]], Sequence[str]]:
    """Der Vorlagenordner nach Rubriken: jeder Unterordner ist eine Rubrik (Name → Dateien); lose Dateien liegen im Ordner selbst."""
    return eigene_kopie(_fw_rubriken(ordner))
