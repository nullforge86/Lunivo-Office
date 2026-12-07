"""Anschluss der Bedienelemente der Diagrammtools an das Framework: liefert die Befehle des Frameworks für das gewählte Diagramm und verbindet
dessen Ereignisse mit dem Fenster.

Gemeinsame Grundlage der übrigen Bausteine dieser Funktion; ``self._dg_anzeige()`` (Baustein der Oberfläche) setzt den ``DiagrammPort`` um."""
from __future__ import annotations

from framework.befehle.diagramm import DiagrammBefehle, tabelle_aufraeumen
from framework.ereignisse import Melder
from framework.schnittstellen.anzeigeports import DiagrammPort
from framework.schnittstellen.datentypen import Art


class DiagrammAnschluss:
    """Anbindung der Diagrammleiste an die Befehle."""
    def _dfw(self, anzeige: DiagrammPort | None = None) -> DiagrammBefehle | None:
        """Die Befehle des Frameworks für den aktuellen Editor (``None`` ohne Dokument); die Ereignisse landen in diesem Fenster.
        ``anzeige``: ein bestimmtes Diagramm statt des gewählten im aktuellen Editor (die Tabelle eines Diagramms im Tabellenprogramm)."""
        anzeige = anzeige if anzeige is not None else self._dg_anzeige()
        if anzeige is None:
            return None
        if getattr(self, "_dg_melder", None) is None:
            self._dg_melder = Melder()
            self._dg_melder.abonnieren(Art.MELDUNG, self._dg_meldung)
            self._dg_melder.abonnieren(Art.OEFFNEN, self._dg_oeffnen)
        return DiagrammBefehle(anzeige, self._dg_melder)

    def _dg_tabelle_entfernen(self, pfad: str) -> None:
        """Die Arbeitsdatei einer beendeten Verbindung zum Tabellenprogramm entfernen."""
        tabelle_aufraeumen(pfad)

    def _dg_aktion(self, aktion: str) -> None:
        """Die Aktion eines Menüeintrags oder einer Kachel ausführen (``element:legende:rechts``, ``typ:linie``, ``optionen:gitter``)."""
        fw = self._dfw()
        if fw is not None:
            fw.ausfuehren(aktion)
