"""Rahmenloses Hauptfenster: verdrahtet Fensterknöpfe (``Fensterpunkte`` aus ``bausteine.rahmen``), Ziehfläche (``fenster_ziehen.py``) und Kanten (``fenster_kanten.py``).

Das Fenster zeichnet keinen Rahmen des Fenstermanagers; Verschieben und Größenänderung übergibt es ihm über ``startSystemMove`` und ``startSystemResize``."""
from __future__ import annotations

from PySide6.QtCore import QEvent, Qt
from PySide6.QtWidgets import QApplication, QWidget

from vcl.oberflaeche.fenster.fenster.fenster_kanten import KantenFilter
from vcl.oberflaeche.fenster.fenster.fenster_ziehen import ZiehFilter
from vcl.oberflaeche.widgets.bausteine.rahmen import Fensterpunkte


class RahmenlosBaustein:
    """Baustein von ``MainWindow``: Fenster ohne Rahmen des Fenstermanagers, Fensterknöpfe rechts in der Reiterleiste."""

    def _rahmenlos_vorbereiten(self) -> None:
        """Vor dem Zeigen des Fensters aufrufen (die Fensterart lässt sich danach nur mit Neuanlage ändern)."""
        self.setWindowFlag(Qt.FramelessWindowHint, True)

    def _rahmenlos_einbauen(self, leiste: QWidget, reiter: QWidget) -> None:
        """Eigene Fensterknöpfe und Ziehflächen einbauen."""
        self.fensterpunkte = Fensterpunkte(self)
        leiste.layout().addWidget(self.fensterpunkte)           # ganz rechts, hinter dem Dehnungsraum
        leiste.installEventFilter(ZiehFilter(self, leiste, leiste))
        reiter.installEventFilter(ZiehFilter(self, leiste, reiter))
        self._kantenfilter = KantenFilter(self)
        QApplication.instance().installEventFilter(self._kantenfilter)

    def changeEvent(self, ev) -> None:
        """Reagiert auf Zustandsänderungen wie Design oder Aktivierung."""
        super().changeEvent(ev)
        if ev.type() in (QEvent.ActivationChange, QEvent.WindowStateChange) and hasattr(self, "fensterpunkte"):
            self.fensterpunkte.update()
