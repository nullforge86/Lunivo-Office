"""Setzt den ``VorschauPort`` des Farmworks mit der Vorschau-Ansicht des Dokumentfensters um (Original ohne Markup, Seriendruck-Vorschau)."""
from __future__ import annotations

import vcl.oberflaeche.widgets.dokumentansicht.ansicht as vorschau_ansicht


class VorschauAdapter:
    """Verbindet die Befehle mit der Vorschauansicht."""
    def __init__(self, tab):
        """Baut VorschauAdapter auf."""
        self._tab = tab

    def zeigen(self, kennung: int, art: str) -> None:
        """Vorschau zeigen."""
        vorschau_ansicht.zeigen(self._tab, kennung, art)

    def aktiv(self, art: str) -> bool:
        """Wahr, wenn die Vorschau läuft."""
        return self._tab is not None and bool(vorschau_ansicht.aktiv(self._tab, art))

    def beenden(self) -> None:
        """Vorschau beenden."""
        vorschau_ansicht.beenden(self._tab)
