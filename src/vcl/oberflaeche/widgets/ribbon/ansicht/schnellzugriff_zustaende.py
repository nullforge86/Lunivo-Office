"""Zustände der Klappe „Schnellzugriff“: was das Band gerade zeigt (für Haken und gewählte Werte)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.band import RegisterBand


class SchnellzugriffZustaende:
    """Abfragen der Klappe ``schnellzugriff``."""

    def schnell_band_gezeigt(self) -> bool:
        """Menüband anzeigen: das Band unter den Reitern ist zu sehen."""
        return self.w.band.band_gezeigt()

    def schnell_gruppennamen_an(self) -> bool:
        """Namen der Menübandgruppen: nur das nicht kompakte Band zeigt sie."""
        return not self.w.band.kompakt

    def schnell_zentriert_an(self) -> bool:
        """Menübandreiter zentriert."""
        return self.w.band.reiter_zentriert

    def schnell_lage_jetzt(self) -> str:
        """Position der Schnellzugriffsleiste."""
        return self.w.band.schnell_lage

    def schnell_befehle(self) -> list[tuple[str, str]]:
        """Alle Befehle, die die Leiste zeigen kann, als (Name, Aktion)."""
        return [(name, aktion) for _sym, name, aktion in RegisterBand.SCHNELL_ALLE]

    def schnell_befehle_gewaehlt(self) -> list[str]:
        """Aktionen der Befehle, die die Leiste gerade zeigt."""
        return self.w.band.schnell_aktionen
