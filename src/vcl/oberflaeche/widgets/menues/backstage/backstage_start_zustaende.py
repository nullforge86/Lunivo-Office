"""Startseite — Zustände der Oberfläche; Regeln und gespeicherter Stand liegen in ``dashboard``."""
from __future__ import annotations

from dashboard.anbindung import alle_dokumente
from dashboard.funktionen import ALLE, sichtbare
from dashboard.hauptfenster import navigation
from dashboard.werkzeugleisten import ansicht, sortierung
from dashboard.werte import Dokumenteintrag


class StartZustaende:
    """Was die Startseite gerade zeigt; Bereich und Filter bleiben beim erneuten Öffnen erhalten."""

    start_bereich = navigation()[0].schluessel
    start_art = ALLE

    def _sortierung(self) -> str:
        """Gewählte Sortierung."""
        return sortierung(self.w.settings)

    def _ansicht(self) -> str:
        """Liste oder Kacheln."""
        return ansicht(self.w.settings)

    def _alle_eintraege(self) -> tuple[Dokumenteintrag, ...]:
        """Zuletzt verwendete Dokumente und Favoriten."""
        return alle_dokumente(self.w.settings)

    def _sichtbare(self, alle: tuple[Dokumenteintrag, ...]) -> tuple[Dokumenteintrag, ...]:
        """Passend zu Bereich, Filter und Suchtext, sortiert."""
        return sichtbare(alle, self.w.settings.recent(), self.start_bereich, self.start_art, self._suchfeld.text(), self._sortierung())
