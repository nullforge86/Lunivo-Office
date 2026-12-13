"""Aktionen der Klappe „Schnellzugriff“: Band zeigen oder ausblenden, Einstellungen für Gruppennamen, Reiter, Position und Befehle setzen.

Was eine Einstellung ändert, baut das Band neu – erst nach dem Klick, denn die Klappe gehört zum Pfeil des Bandes, das ersetzt wird."""
from __future__ import annotations

import json

from PySide6.QtCore import QTimer

from vcl.oberflaeche.widgets.ribbon.band import RegisterBand


class SchnellzugriffAktionen:
    """Bedienaktionen der Klappe ``schnellzugriff``."""

    def schnell_band_zeigen(self, an: bool) -> None:
        """Menüband anzeigen oder ausblenden."""
        self.w.band.band_zeigen(an)

    def schnell_gruppennamen(self, an: bool) -> None:
        """Namen der Menübandgruppen: dieselbe Einstellung wie Optionen ▸ Ansicht ▸ „Kompaktes Menüband“, nur umgekehrt."""
        self.w.settings.set("ui/band_kompakt", not an)
        self._schnell_neu_bauen()

    def schnell_zentriert(self, an: bool) -> None:
        """Menübandreiter zentriert."""
        self.w.settings.set("ui/reiter_zentriert", an)
        self._schnell_neu_bauen()

    def schnell_lage_setzen(self, lage: str) -> None:
        """Position der Schnellzugriffsleiste: im Kopfbereich, unter dem Menüband oder schwebend."""
        self.w.settings.set("ui/schnellzugriff_lage", lage)
        self._schnell_neu_bauen()

    def schnell_befehl_umschalten(self, aktion: str) -> None:
        """Befehl in die Leiste aufnehmen oder aus ihr nehmen; die Leiste zeigt ihre Befehle in der Reihenfolge des Verzeichnisses."""
        gewaehlt = set(self.w.band.schnell_aktionen) ^ {aktion}
        self.w.settings.set("ui/schnellzugriff", json.dumps([a for _sym, _name, a in RegisterBand.SCHNELL_ALLE if a in gewaehlt]))
        self._schnell_neu_bauen()

    def _schnell_neu_bauen(self) -> None:
        """Band nach dem Klick neu bauen."""
        QTimer.singleShot(0, self.w.neu_bauen_band)
