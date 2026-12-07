"""Muster der Schattierung und der Musterfüllung: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from writer.werte import unveraenderlich


def muster_vorlagen() -> tuple[tuple[str, str, str], ...]:
    """Liefert muster vorlagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.MUSTER)

def name_von(schluessel: str) -> str:
    """Reicht ``name_von`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.name_von(schluessel)
