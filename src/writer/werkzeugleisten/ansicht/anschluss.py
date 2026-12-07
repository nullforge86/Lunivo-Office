"""Anschluss der Bedienelemente „Ansicht“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor und leitet dessen Meldungen in die
Statusleiste. ``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Art, Ereignis
from framework.befehle.ansicht import AnsichtBefehle
from framework.ereignisse import Melder


class AnsichtAnschluss:
    """Anbindung der Ansicht-Leiste an die Befehle."""
    def _ansicht(self) -> AnsichtBefehle | None:
        """Die Befehle des Farmworks für den aktuellen Editor (``None`` ohne Dokument)."""
        if self.ed is None:
            return None
        if getattr(self, "_an_melder", None) is None:
            self._an_melder = Melder()
            self._an_melder.abonnieren(Art.MELDUNG, self._an_meldung)
        return AnsichtBefehle(self.ed, self._an_melder)

    def _an_meldung(self, e: Ereignis) -> None:
        """Meldung in der Statuszeile zeigen."""
        self.w.statusBar().showMessage(e.text, e.daten.get("dauer_ms", 4000))
