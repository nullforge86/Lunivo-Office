"""Aktionen der Fenster-Knöpfe in der Ansicht: neues Fenster, Fenster anordnen, Fensterliste."""
from __future__ import annotations


class FensterAktionen:
    """Bedienaktionen für Fenster und ihre Anordnung."""
    def neuesFenster(self, k=None):
        """Bedienaktion »neues Fenster«."""
        self.w.neues_fenster()

    def fensterNebeneinander(self, k=None):
        """Bedienaktion »fenster Nebeneinander«."""
        self.w.fenster_anordnen("nebeneinander")

    def fensterUntereinander(self, k=None):
        """Bedienaktion »fenster Untereinander«."""
        self.w.fenster_anordnen("untereinander")

    def fensterKacheln(self, k=None):
        """Bedienaktion »fenster Kacheln«."""
        self.w.fenster_anordnen("kacheln")

    def fensterListe(self, k=None):
        """Bedienaktion »fenster Liste«."""
        self._popup(self.w.fensterliste_menue())
