"""Die Übersetzungsansicht im KI-Bereich der Seitenleiste (über dem KI-Chat). Hier wird nur zusammengesetzt: Daten (``anschluss``), Aktionen, Menü (``klappen``),
Teile und Rahmen (``aufbau``), Ereignisse und Zustand."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.zustaende import anordnen, spalte

from .aktionen import aktionen
from .anschluss import daten
from .aufbau import rahmen, teile
from .ereignisse import verbinden
from .klappen import klappe
from .zustaende import anfangen, markierung_uebernehmen, oeffnen


class UebersetzungAnsicht(QWidget):
    """Übersetzungsbereich der Seitenleiste."""
    def __init__(self, fenster, zurueck: Callable[[], None]):
        """Baut UebersetzungAnsicht auf."""
        super().__init__()
        self.fenster = fenster
        self.daten = daten()
        self.verlauf: tuple = ()                    # nur für diese Sitzung: übersetzter Text bleibt nicht auf der Platte
        self.schrift = self.daten["schrift_vorgabe"]
        self.beim_markieren = False
        self.uebernommen = ""
        self.eigen = False
        self.aktionen = aktionen(self, zurueck)
        kopf = rahmen(self.daten, klappe(self), self.aktionen)
        spalte("kein", self).addWidget(kopf)
        self.teile = teile(self.daten, self.aktionen)
        anordnen(kopf.inhalt, self.daten["aufbau"], self.teile)
        anfangen(self)
        verbinden(self)

    def oeffnen(self) -> None:
        """Ansicht öffnen."""
        oeffnen(self)

    def nachziehen(self) -> None:
        """Markierung übernehmen."""
        markierung_uebernehmen(self)
