"""Anbindung der Oberfläche an ``core.text.feldanweisung`` über ``framework.anbindung.felder_text_kern``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations


from framework.anbindung import ohne_schalter as _fw_ohne_schalter
from writer.werte import eigene_kopie


def ohne_schalter(anweisung: str) -> str:
    """Liefert ohne schalter als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_ohne_schalter(anweisung))
