"""Bildeffekte: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import EffektDaten
from writer.werte import unveraenderlich


def bildeffekte_abschluesse() -> tuple[tuple[str, str], ...]:
    """Liefert bildeffekte abschluesse als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.ABSCHLUSS)

def vorgabe() -> EffektDaten:
    """Reicht ``vorgabe`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.vorgabe()
