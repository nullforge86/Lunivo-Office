"""Schwebende Leiste: ein Rahmen mit Griff, der frei über einer Fläche liegt und mit der Maus verschoben wird.

Kein eigenes Fenster (kein Kopf, kein ✕): die Leiste ist ein Kind der Fläche und bleibt beim Ziehen ganz darin. Gezogen wird an jeder Stelle,
die den Klick nicht selbst nimmt (Griff, Rand); die Knöpfe darin bleiben bedienbar.

    leiste = schwebeleiste(inhalt)
    schweben_lassen(leiste, flaeche)          # oben links auf ``flaeche``, vor allen anderen Kindern"""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, QPoint, Qt
from PySide6.QtWidgets import QFrame, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import RAND_SCHWEBELEISTE
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe


def _begrenzt(w: QWidget, p: QPoint) -> QPoint:
    """``p`` so weit verschoben, dass ``w`` ganz in seinem Elternwidget liegt."""
    el = w.parentWidget()
    if el is None:
        return p
    return QPoint(max(0, min(p.x(), el.width() - w.width())), max(0, min(p.y(), el.height() - w.height())))


class _Ziehen(QObject):
    """Ereignisfilter: linke Maustaste gedrückt halten und ziehen verschiebt das Widget im Elternwidget."""

    def __init__(self, w: QWidget):
        """Baut _Ziehen auf."""
        super().__init__(w)
        self._w = w
        self._griff: QPoint | None = None                      # Stelle im Widget, an der es gepackt wurde

    def eventFilter(self, quelle: QObject, e: QEvent) -> bool:
        """Drücken merkt den Griff, Ziehen verschiebt, Loslassen beendet."""
        art = e.type()
        if art == QEvent.MouseButtonPress and e.button() == Qt.LeftButton:
            self._griff = e.position().toPoint()
            return True
        if art == QEvent.MouseMove and self._griff is not None:
            self._w.move(_begrenzt(self._w, self._w.mapToParent(e.position().toPoint()) - self._griff))
            return True
        if art == QEvent.MouseButtonRelease and self._griff is not None:
            self._griff = None
            return True
        return False


def schwebeleiste(inhalt: QWidget) -> QFrame:
    """Rahmen mit Griff links und ``inhalt`` daneben, mit der Maus verschiebbar."""
    leiste = rahmen_rahmen("panel", name="schwebeLeiste")
    zeile = reihe("leiste", leiste)
    griff = rahmen_rahmen("linie_senkrecht")
    griff.setCursor(Qt.SizeAllCursor)
    zeile.addWidget(griff)
    zeile.addWidget(inhalt)
    leiste.installEventFilter(_Ziehen(leiste))
    return leiste


def schweben_lassen(leiste: QWidget, flaeche: QWidget) -> None:
    """Die Leiste über ``flaeche`` legen: oben links mit dem Rand ``RAND_SCHWEBELEISTE``, vor allen anderen Kindern."""
    leiste.setParent(flaeche)
    leiste.adjustSize()
    leiste.move(_begrenzt(leiste, QPoint(*RAND_SCHWEBELEISTE)))
    leiste.raise_()
    leiste.show()
