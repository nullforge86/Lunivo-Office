"""Vorschläge für ein unbekanntes Wort: die Steuerung der Oberfläche. Reicht die Abfrage an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import korrektur as befehle


def vorschlaege_fuer(wort: str, hoechstens: int = 6, eigenes: str = "") -> tuple[str, ...]:
    """Reicht ``vorschlaege_fuer`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.vorschlaege_fuer(wort, hoechstens, eigenes)
