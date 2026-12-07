"""Silbenfarben: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter; die Oberfläche kennt weder Kern noch Speicher."""
from __future__ import annotations

from framework.befehle import ansicht as befehle
from framework.schnittstellen.programm import Einstellungen
from framework.schnittstellen.datentypen import SilbenEinstellung, SilbenKatalog


def katalog() -> SilbenKatalog:
    """Katalog der Silbenfarben."""
    return befehle.silbenfarben_katalog()


def einstellung_lesen(e: Einstellungen) -> SilbenEinstellung:
    """Reicht ``einstellung_lesen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.einstellung_lesen(e)


def einstellung_speichern(e: Einstellungen, k: SilbenEinstellung) -> None:
    """Einstellung der Silbenfarben speichern."""
    befehle.einstellung_speichern(e, k)


def neue_einstellung(**felder: object) -> SilbenEinstellung:
    """Reicht ``neue_einstellung`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.neue_einstellung(**felder)


def farben(k: SilbenEinstellung) -> tuple[str, ...]:
    """Reicht ``farben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.farben(k)


def silben(wort: str, sprache: str = "de_DE") -> tuple[str, ...]:
    """Reicht ``silben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.silben(wort, sprache)


def fuer_den_druck(k: SilbenEinstellung) -> SilbenEinstellung | None:
    """Reicht ``fuer_den_druck`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.fuer_den_druck(k)
