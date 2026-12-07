"""Wasserzeichen: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import Wasserzeichenangabe
from writer.werte import unveraenderlich


def wasserzeichen_vorgaben() -> tuple[str, ...]:
    """Liefert wasserzeichen vorgaben als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.VORGABEN)


def wasserzeichen_groessen() -> tuple[int, ...]:
    """Liefert wasserzeichen groessen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.GROESSEN)


def wasserzeichen_zooms() -> tuple[int, ...]:
    """Liefert wasserzeichen zooms als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.ZOOMS)


def wasserzeichen_horizontal() -> tuple[tuple[str, str], ...]:
    """Liefert wasserzeichen horizontal als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.HORIZONTAL)


def wasserzeichen_vertikal() -> tuple[tuple[str, str], ...]:
    """Liefert wasserzeichen vertikal als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.WASSERZEICHEN_VERTIKAL)


def wasserzeichen_formate() -> tuple[tuple[int, str], ...]:
    """Liefert wasserzeichen formate als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.FORMATE)


def wasserzeichen_standard_farbe() -> str:
    """Standardfarbe des Wasserzeichens."""
    return str(befehle.STANDARD_FARBE)

def da(w: Wasserzeichenangabe | None) -> bool:
    """Reicht ``da`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.da(w)
