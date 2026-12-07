"""Anbindung der Oberfläche an ``core.formatierung.schrift.zeichenzusatz`` über ``framework.anbindung.zeichenzusatz``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import (ausrichtungen as _fw_ausrichtungen, formen_aus_zeichenzusatz, vorlagen_aus_zeichenzusatz, ruby_text as _fw_ruby_text,
    umschlossen_text as _fw_umschlossen_text)
from writer.werte import eigene_kopie


@cache
def ausrichtungen():
    """Liefert ausrichtungen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_ausrichtungen())


@cache
def formen():
    """Liefert formen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(formen_aus_zeichenzusatz())


@cache
def vorlagen():
    """Liefert vorlagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorlagen_aus_zeichenzusatz())


def ruby_text(ruby: str, ausrichtung: str = 'zentriert', abstand: float = 0.0, groesse: float = 7.0) -> str:
    """Rubytext für die Speicherung."""
    return eigene_kopie(_fw_ruby_text(ruby, ausrichtung, abstand, groesse))


def umschlossen_text(form: str, vorlage: str) -> str:
    """Umschlossene Zeichen für die Speicherung."""
    return eigene_kopie(_fw_umschlossen_text(form, vorlage))
