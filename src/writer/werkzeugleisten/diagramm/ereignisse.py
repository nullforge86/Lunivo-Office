"""Ereignisse des Frameworks für die Diagrammtools in der Oberfläche: Meldungen in die Statuszeile, die Seitenleiste „Formatierung“ öffnen."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Ereignis


class DiagrammEreignisse:
    """Reaktionen auf Ereignisse des Diagramms."""
    def _dg_meldung(self, e: Ereignis) -> None:
        """Meldung anzeigen."""
        self.w.lbl_msg.setText(e.text)

    def _dg_oeffnen(self, e: Ereignis) -> None:
        """Weitere Optionen öffnen."""
        if e.text == "format":                                          # „Weitere Optionen …“: den Diagrammteil wählen, dann die Seitenleiste
            vorhanden = dict(self.diagrammTeile())
            self.diagrammTeilWaehlen(None, e.daten["teil"] if e.daten["teil"] in vorhanden else e.daten["ersatz"])
            self.w.diagrammformat_seitenleiste()
        elif e.text == "tabelle":                                       # „Daten bearbeiten“: die Tabelle im Tabellenprogramm des Rechners öffnen
            self._dg_tabelle_oeffnen(e.daten["pfad"])
