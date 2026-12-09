"""Startseite — Aktionen: was ein Klick auslöst."""
from __future__ import annotations

import os

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

from dashboard.anbindung import dokument_vergessen, favorit_setzen
from dashboard.werkzeugleisten import ansicht_merken, sortierung_merken


class StartAktionen:
    """Bedienaktionen der Startseite."""

    def _bereich_waehlen(self, schluessel: str) -> None:
        """Eintrag der linken Leiste."""
        if schluessel == "oeffnen":
            self.schliessen.emit()
            self.w.open_dialog()
        else:
            self.start_bereich = schluessel
            self._bereich_zeigen()

    def _neues_dokument(self) -> None:
        """Startseite verlassen und ein neues Dokument anlegen."""
        self.schliessen.emit()
        self.w.new_document()

    def _zum_editor(self) -> None:
        """Zurück zum Writer; ohne offenes Dokument entsteht ein neues."""
        self.schliessen.emit()
        if self.w.current_tab() is None:
            self.w.new_document()

    def _einstellungen(self) -> None:
        """Die vorhandene Optionen-Ansicht."""
        self._zeigen("optionen")

    def _art_waehlen(self, art: str) -> None:
        """Filter nach Dokumentart."""
        self.start_art = art
        self._liste_neu()

    def _sortierung_waehlen(self, wert: str) -> None:
        """Sortierung merken und anwenden."""
        sortierung_merken(self.w.settings, wert)
        self._liste_neu()

    def _ansicht_waehlen(self, wert: str) -> None:
        """Liste oder Kacheln."""
        ansicht_merken(self.w.settings, wert)
        self._liste_neu()

    def _waehlen(self, pfad: str | None) -> None:
        """Dokument auswählen; ``None`` blendet die Details aus."""
        self._gewaehlter_pfad = pfad
        for p, k in self._dokumentknoepfe.items():
            k.setChecked(p == pfad)
        self._details_fuellen()

    def _dokument_oeffnen(self, pfad: str) -> None:
        """Startseite verlassen und das Dokument öffnen."""
        self.schliessen.emit()
        self.w.open_path(pfad)

    def _ordner_zeigen(self, pfad: str) -> None:
        """Den Ordner der Datei im Dateimanager öffnen."""
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(os.path.abspath(pfad))))

    def _favorit_umschalten(self, pfad: str, an: bool) -> None:
        """Favorit setzen oder entfernen."""
        favorit_setzen(self.w.settings, pfad, an)
        self._liste_fuellen()

    def _dokument_entfernen(self, pfad: str) -> None:
        """Aus „Zuletzt verwendet“ und den Favoriten nehmen (die Datei bleibt)."""
        dokument_vergessen(self.w.settings, pfad)
        self._liste_fuellen()
