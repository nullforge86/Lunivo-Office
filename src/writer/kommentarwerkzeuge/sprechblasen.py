"""Sprechblasen: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import ansicht as befehle
from framework.schnittstellen.programm import Einstellungen
from framework.schnittstellen.datentypen import BlasenEinstellung, BlasenKatalog, BlasenSchrift, Sprechblase


def katalog() -> BlasenKatalog:
    """Katalog der Sprechblasen."""
    return befehle.sprechblasen_katalog()


def konfig_lesen(e: Einstellungen) -> BlasenEinstellung:
    """Reicht ``konfig_lesen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.konfig_lesen(e)


def breite_mm(konfig: BlasenEinstellung) -> float:
    """Reicht ``breite_mm`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.breite_mm(konfig)


def aktiv(konfig: BlasenEinstellung) -> bool:
    """Reicht ``aktiv`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.aktiv(konfig)


def blasen_px(schluessel: str) -> int:
    """Reicht ``blasen_px`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.blasen_px(schluessel)


def karten_pt(schluessel: str) -> float:
    """Reicht ``karten_pt`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.karten_pt(schluessel)


def blasen_schrift(px: float) -> BlasenSchrift:
    """Reicht ``blasen_schrift`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.blasen_schrift(px)


def sammeln(kennung: int, verwenden: str = "Nur für Kommentare") -> tuple[Sprechblase, ...]:
    """Reicht ``sammeln`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.sammeln(kennung, verwenden)


def messen(blase: Sprechblase, breite: float, schrift: BlasenSchrift) -> float:
    """Reicht ``messen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.messen(blase, breite, schrift)


def stapeln(anker_y: list[float], hoehen: list[float], unten: float, abstand: float = 6.0) -> list[float]:
    """Reicht ``stapeln`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.stapeln(anker_y, hoehen, unten, abstand)


def ortszeit(iso: str) -> str:
    """Reicht ``ortszeit`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.ortszeit(iso)
