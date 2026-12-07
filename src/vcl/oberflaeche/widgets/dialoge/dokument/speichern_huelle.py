"""Speichern-Fenster, Fensterhülle: eigener Rahmen ohne Titelbalken des Desktops, Kopfzeile mit Vergrößern/Schließen, Verschieben und Größe ziehen.

Als Mischklasse vor ``QDialog`` gestellt: ``class X(FensterHuelle, QDialog)``. Die Hülle kennt nur das Fenster, nicht dessen Inhalt."""
from __future__ import annotations

from PySide6.QtCore import Qt

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, GROESSE_FENSTER_SPEICHERN, HOEHE_KNOPF_GROSS
from vcl.oberflaeche.widgets.bausteine.farben import grundschrift
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_leiste import symbol, werkzeug_knopf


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
        """Rechts oben: Vergrößern (wenn ``maximieren``) und Schließen."""
        kopf = reihe("eng")
        kopf.addStretch(1)
        if maximieren:
            kopf.addWidget(werkzeug_knopf(symbol("maximize"), _t("speichern.maximieren"), self._maximieren))
        kopf.addWidget(werkzeug_knopf(symbol("x"), _t("speichern.schliessen"), self.reject))
        return kopf

    def _maximieren(self) -> None:
        """Fenster maximieren oder wiederherstellen."""
        self.showNormal() if self.isMaximized() else self.showMaximized()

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
