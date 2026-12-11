"""Speichern-Fenster, Fensterhülle: eigener Rahmen ohne Titelbalken des Desktops, Kopfzeile mit Vergrößern/Schließen, Verschieben und Größe ziehen.

Die Knöpfe oben rechts sind dieselben Systemknöpfe wie im Hauptfenster (``Fensterpunkte``: Reihenfolge und Bilder aus dem Fensterthema).
Als Mischklasse vor ``QDialog`` gestellt: ``class X(FensterHuelle, QDialog)``. Die Hülle kennt nur das Fenster, nicht dessen Inhalt."""
from __future__ import annotations

from PySide6.QtCore import QEvent, Qt

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, GROESSE_FENSTER_SPEICHERN, HOEHE_KNOPF_GROSS
from vcl.oberflaeche.widgets.bausteine.farben import grundschrift
from vcl.oberflaeche.widgets.bausteine.rahmen import Fensterpunkte
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe


class FensterHuelle:
    """Gemeinsamer Fensterrahmen der Dateidialoge."""
    OBJEKTNAME = "speichernFenster"

    def huelle_einrichten(self, titel: str) -> None:
        """Titel und Schrift einrichten."""
        grundschrift(self)
        self.setWindowTitle(titel)
        self.setObjectName(self.OBJEKTNAME)
        self.setWindowFlag(Qt.FramelessWindowHint, True)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.resize(*GROESSE_FENSTER_SPEICHERN)

    def huelle_kopfzeile(self, maximieren: bool = True):
        """Rechts oben die Systemknöpfe: Vergrößern (wenn ``maximieren``) und Schließen."""
        kopf = reihe("eng")
        kopf.addStretch(1)
        self.fensterpunkte = Fensterpunkte(self, ("maximize", "close") if maximieren else ("close",))
        self.fensterpunkte.setFixedHeight(HOEHE_KNOPF_GROSS)
        kopf.addWidget(self.fensterpunkte)
        return kopf

    def changeEvent(self, ev) -> None:
        """Knöpfe neu zeichnen, wenn sich Aktivierung oder Fensterzustand ändern (das Thema zeichnet sie je Zustand anders)."""
        super().changeEvent(ev)
        if ev.type() in (QEvent.ActivationChange, QEvent.WindowStateChange) and hasattr(self, "fensterpunkte"):
            self.fensterpunkte.update()

    def _rand_an(self, pos) -> Qt.Edges:
        """Welche Fensterränder liegen unter der Maus (zum Ziehen der Größe)?"""
        k = Qt.Edges()
        if pos.x() < ABSTAND_KLEIN: k |= Qt.LeftEdge
        if pos.x() > self.width() - ABSTAND_KLEIN: k |= Qt.RightEdge
        if pos.y() < ABSTAND_KLEIN: k |= Qt.TopEdge
        if pos.y() > self.height() - ABSTAND_KLEIN: k |= Qt.BottomEdge
        return k

    def mousePressEvent(self, e) -> None:
        """Reagiert auf das Drücken einer Maustaste."""
        if e.button() == Qt.LeftButton and self.windowHandle() is not None and not self.isMaximized():
            kanten = self._rand_an(e.position().toPoint())
            if kanten:
                self.windowHandle().startSystemResize(kanten)
                return
            if e.position().y() < HOEHE_KNOPF_GROSS:                      # oberste Zeile: Fenster verschieben
                self.windowHandle().startSystemMove()
                return
        super().mousePressEvent(e)
