"""Anheften und Lösen der rechten Seitenleiste. Hier wird nur zusammengesetzt: Daten und gemerkte Wahl (``anschluss``), Griff, Ereignisse
und Aktionen.

Der Griff über der Randleiste löst Feld und Randleiste als schwebendes Fenster (anklicken oder herausziehen) und dockt sie wieder an.
Die Nadel im Kopf der Felder: angeheftet bleibt die Seitenleiste offen, gelöst schließt sie sich beim Klick ins Dokument."""
from __future__ import annotations

from PySide6.QtCore import QObject, QPoint
from PySide6.QtWidgets import QApplication, QWidget

from .aktionen import andocken, loesen
from .anschluss import angeheftet_merken, daten, gemerkt_angeheftet
from .ereignisse import Aussenklick, Griffzug
from .griff import griff_bauen


class Andockung(QObject):
    def __init__(self, fenster, feld: QWidget, rand: QWidget):
        super().__init__(feld)
        self.fenster, self.feld, self.rand = fenster, feld, rand
        self.daten = daten()
        self.angeheftet = gemerkt_angeheftet(fenster)
        self.fenster_schwebend: QWidget | None = None
        self.griff = griff_bauen(self.daten["griff"])
        self.griff.installEventFilter(Griffzug(self))
        QApplication.instance().installEventFilter(Aussenklick(self))

    @property
    def schwebt(self) -> bool:
        return self.fenster_schwebend is not None

    def anheften_setzen(self, an: bool) -> None:
        self.angeheftet = an
        angeheftet_merken(self.fenster, an)

    def loesen(self, wo: QPoint | None = None) -> None:
        loesen(self, wo)

    def andocken(self) -> None:
        andocken(self)
