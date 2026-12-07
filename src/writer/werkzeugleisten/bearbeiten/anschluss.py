"""Anschluss der Bedienelemente „Bearbeiten“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor und leitet Meldungen in die Statusleiste.
``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Art, Ereignis
from framework.befehle.bearbeiten import BearbeitenBefehle
from framework.ereignisse import Melder


class BearbeitenAnschluss:
    """Anbindung der Bearbeiten-Leiste an die Befehle."""
    def _bearbeiten(self) -> BearbeitenBefehle | None:
        """Die Befehle des Farmworks für den aktuellen Editor (``None`` ohne Dokument)."""
        if self.ed is None:
            return None
        if getattr(self, "_be_melder", None) is None:
            self._be_melder = Melder()
            self._be_melder.abonnieren(Art.MELDUNG, self._be_meldung)
        return BearbeitenBefehle(self.ed, self._be_melder)

    def _be_meldung(self, e: Ereignis) -> None:
        """Meldung in der Statuszeile zeigen."""
        self.w.statusBar().showMessage(e.text, e.daten.get("dauer_ms", 4000))
