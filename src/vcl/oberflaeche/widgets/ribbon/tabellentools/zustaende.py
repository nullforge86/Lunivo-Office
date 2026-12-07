"""Zustände im Reiter „Tabellentools“: wiederholte Kopfzeilen und ob Teilen nach Spalten oder Rechnen gerade geht."""
from __future__ import annotations

from writer.funktionen import tabellentools as TT


class TabellenToolsZustaende:
    """Knopfzustände des Reiters „Tabellenlayout“."""
    def an_tabelleKopfWiederholen(self) -> bool:
        """Schaltzustand von »tabelle Kopf Wiederholen«: Wahr, wenn eingeschaltet."""
        e, t = self._tab()
        return bool(t) and TT.kopfzeilen(e.kennung, t.id) > 0

    def _spalten_teilbar(self, e, t) -> bool:
        """Wahr, wenn die Spalten teilbar sind."""
        return TT.spalten_teilbar(e.kennung, t.id, t.tabelle.anker(t.zeile, t.spalte)[1])

    def kann_klappe_tabelleSchnellrechnen(self) -> bool:
        """Wahr, wenn »klappe tabelle Schnellrechnen« derzeit möglich ist."""
        e, t = self._tab()
        bereich = e.zellen_im_bereich() if t else None
        return bereich is not None and len(bereich[1]) > 1
