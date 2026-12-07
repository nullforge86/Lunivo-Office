"""Textbausteine (AutoText) für die Oberfläche: Listen als unveränderliche Werte, Merken und Einfügen über das Framework anhand der Kennung."""
from __future__ import annotations

from framework.befehle import bearbeiten as _fw
from framework.schnittstellen.datentypen import Baustein


def laden() -> tuple[Baustein, ...]:
    """Die eigenen Textbausteine."""
    return _fw.bausteine_eigene()


def standard() -> tuple[Baustein, ...]:
    """Die mitgelieferten Textbausteine."""
    return _fw.bausteine_standard()


def finde_kuerzel(kuerzel: str) -> Baustein | None:
    """Baustein zum Kürzel; ``None``, wenn es keinen gibt."""
    return _fw.baustein_fuer_kuerzel(kuerzel)


def hinzufuegen(kennung: int, name: str, kuerzel: str = "") -> None:
    """Die Auswahl des Dokuments ``kennung`` als eigenen Baustein ``name`` speichern."""
    _fw.baustein_merken(kennung, name, kuerzel)


def entfernen(name: str) -> None:
    """Baustein mit dem Namen entfernen."""
    _fw.baustein_entfernen(name)


def einfuegen(kennung: int, baustein: Baustein) -> bool:
    """Fügt den Baustein an der Schreibmarke des Dokuments ``kennung`` ein; ``False``, wenn der Kern ablehnt."""
    return _fw.baustein_einfuegen(kennung, baustein.name, baustein.standard)
