"""Zustände im Reiter „Tabellenstil“: Stift, Themenfarbe, Haken und Stil der Tabelle, Zeichenmodus."""
from __future__ import annotations

from writer.funktionen.tabellenstil import Stift, neuer_stift
from writer.werkzeugleisten.tabellenstil import stand, themenfarben


class TabellenStilZustaende:
    """Knopfzustände des Reiters „Tabellenstil“."""
    def ts_stift(self) -> Stift:
        """Aktueller Rahmenstift."""
        if getattr(self, "_ts_stift", None) is None:
            self._ts_stift = neuer_stift()
        return self._ts_stift

    def _ts_stand(self):
        """Stilstand der aktuellen Tabelle."""
        e, t = self._tab()
        return stand(e.kennung, t.id) if t else None

    def ts_farbe(self) -> str:
        """Themenfarbe: die des Stils der Tabelle, sonst die zuletzt gewählte."""
        s = self._ts_stand()
        if s is not None and s.farbe:
            return s.farbe
        return getattr(self, "_ts_farbe", "") or themenfarben()[0].wert

    def ts_optionen(self) -> int:
        """Aktive Stiloptionen."""
        s = self._ts_stand()
        return s.optionen if s is not None else 0

    def ts_schluessel(self) -> str:
        """Schlüssel des angewendeten Stils."""
        s = self._ts_stand()
        return s.schluessel if s is not None else ""

    def _ts_modus(self, modus: str) -> bool:
        """Wahr, wenn der Mausmodus aktiv ist."""
        return bool(self.ed) and self.ed.ansicht.tabellen_modus == modus

    def an_tabelleZeichnen(self) -> bool:
        """Schaltzustand von »tabelle Zeichnen«: Wahr, wenn eingeschaltet."""
        return self._ts_modus("stift")

    def an_tabelleRadierer(self) -> bool:
        """Schaltzustand von »tabelle Radierer«: Wahr, wenn eingeschaltet."""
        return self._ts_modus("radierer")
