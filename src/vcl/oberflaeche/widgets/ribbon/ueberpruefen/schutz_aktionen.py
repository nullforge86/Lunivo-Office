"""Aktion zum Dokumentschutz (Überprüfen ▸ Bearbeitung einschränken): die Seite in der rechten Seitenleiste öffnen."""
from __future__ import annotations

from writer.funktionen.seitenbereiche import bereichskatalog


class SchutzAktionen:
    def bearbeitungEinschraenken(self, k=None):
        if self.w.current_tab() is None:
            return
        self.w.sidebar.bereich_oeffnen(bereichskatalog.SCHUTZ)
