"""Formatvorlagen: ordnet die Bedienung (Katalog, Band, Tastenkürzel) den Framework-Befehlen zu."""
from __future__ import annotations

from collections.abc import Mapping

from framework.befehle import bearbeiten as _befehle


def formatvorlage_anwenden(kennung: int, name: str) -> bool:
    """Reicht ``formatvorlage_anwenden`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.formatvorlage_anwenden(kennung, name)


def formatvorlage_abgleichen(kennung: int, name: str) -> bool:
    """Reicht ``formatvorlage_abgleichen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.formatvorlage_abgleichen(kennung, name)


def vorlage_stellen(kennung: int, name: str) -> tuple[tuple[int, int], ...]:
    """(von, bis) für jeden Absatz mit der Vorlage ``name``."""
    return _befehle.vorlage_stellen(kennung, name)


def vorlage_formate_entfernen(kennung: int, name: str) -> int:
    """Reicht ``vorlage_formate_entfernen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.vorlage_formate_entfernen(kennung, name)


def tabs_als_text(stopps: tuple[tuple[float, str, str], ...]) -> str:
    """Reicht ``tabs_als_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.tabs_als_text(tuple(stopps))


def tabs_aus_text(text: str | None) -> tuple[tuple[float, str, str], ...]:
    """Reicht ``tabs_aus_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.tabs_aus_text(text)


def formatvorlage_aus_auswahl(kennung: int) -> Mapping[str, str | float | int | bool]:
    """Reicht ``formatvorlage_aus_auswahl`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.formatvorlage_aus_auswahl(kennung)
