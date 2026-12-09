"""Zuletzt verwendete Dokumente und Favoriten in den Programmeinstellungen lesen und ändern."""
from __future__ import annotations

from dashboard.anbindung.plan import eintraege
from dashboard.werte import Dokumenteintrag
from framework.schnittstellen.programm import Einstellungen


def alle_dokumente(einstellungen: Einstellungen) -> tuple[Dokumenteintrag, ...]:
    """Zuletzt verwendete Dokumente und Favoriten."""
    return eintraege(einstellungen.recent(), einstellungen.favoriten())


def favorit_setzen(einstellungen: Einstellungen, pfad: str, an: bool) -> None:
    """Favorit setzen oder entfernen."""
    einstellungen.favorit_setzen(pfad, an)


def dokument_vergessen(einstellungen: Einstellungen, pfad: str) -> None:
    """Aus „Zuletzt verwendet“ und den Favoriten nehmen (die Datei bleibt)."""
    einstellungen.remove_recent(pfad)
    einstellungen.favorit_setzen(pfad, False)
