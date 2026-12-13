"""Zeichenfläche: Striche mit der Maus, dem Finger (Touchscreen) oder dem Stift (Grafiktablett) zeichnen, zum Beispiel eine Unterschrift.

Der Baustein kennt nur seine Striche und meldet jede Änderung (``geaendert``); was daraus wird, entscheidet der Aufrufer. Ein Finger auf der Fläche
zeichnet und rollt das Fenster nicht; Touch- und Stiftereignisse werden angenommen, damit Qt keine zweite Mausspur daraus macht."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QPointF, Qt, Signal
from PySide6.QtGui import QColor, QEventPoint, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import BILDPUNKTE_JE_PUNKT, HOEHE_ZEICHENFELD
from vcl.oberflaeche.widgets.bausteine.farben import Farbe

_TOUCH_ENDE = (QEvent.TouchEnd, QEvent.TouchCancel)
_TOUCH = (QEvent.TouchBegin, QEvent.TouchUpdate) + _TOUCH_ENDE


class Zeichenfeld(QWidget):
    """Weiße Fläche mit Rand, auf der gezeichnet wird. ``striche()`` liefert je Strich seine Punkte (Bildpunkte der Fläche), ``leeren()`` löscht alles,
    ``stift(farbe, staerke_pt)`` setzt Farbe und Strichstärke der Anzeige."""
    geaendert = Signal()

    def __init__(self, name: str = "", parent: QWidget | None = None):
        """Leere Fläche in der Höhe ``HOEHE_ZEICHENFELD``; die Breite folgt dem Fenster."""
        super().__init__(parent)
        self._striche: list[list[QPointF]] = []
        self._aktiv = False
        self._finger: int | None = None                       # der Finger, der gerade zeichnet (weitere Finger zählen nicht)
        self._farbe, self._staerke = QColor(Farbe.SCHWARZ), 1.0
        self.setAttribute(Qt.WA_AcceptTouchEvents, True)
        self.setMinimumHeight(HOEHE_ZEICHENFELD)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setCursor(Qt.CrossCursor)
        self.setAccessibleName(name)

    # ---- Werte --------------------------------------------------------------------------------------------------------------
    def stift(self, farbe: str, staerke_pt: float) -> None:
        """Farbe (Hex-Text) und Strichstärke in Punkt, mit denen die Striche gezeigt werden."""
        self._farbe, self._staerke = QColor(farbe), float(staerke_pt)
        self.update()

    def striche(self) -> tuple[tuple[tuple[float, float], ...], ...]:
        """Je Strich die Punkte (x, y) in Bildpunkten der Fläche."""
        return tuple(tuple((p.x(), p.y()) for p in s) for s in self._striche if s)

    def leer(self) -> bool:
        """Wahr, solange nichts gezeichnet ist."""
        return not any(self._striche)

    def leeren(self) -> None:
        """Alle Striche löschen."""
        self._striche.clear()
        self._aktiv, self._finger = False, None
        self.update()
        self.geaendert.emit()

    # ---- Ein Strich ---------------------------------------------------------------------------------------------------------
    def _anfang(self, p: QPointF) -> None:
        """Neuen Strich am Punkt ``p`` beginnen."""
        self._striche.append([QPointF(p)])
        self._aktiv = True
        self.update()

    def _weiter(self, p: QPointF) -> None:
        """Den laufenden Strich bis ``p`` verlängern."""
        if self._aktiv:
            self._striche[-1].append(QPointF(p))
            self.update()

    def _ende(self) -> None:
        """Den laufenden Strich abschließen."""
        if self._aktiv:
            self._aktiv, self._finger = False, None
            self.geaendert.emit()

    # ---- Maus ---------------------------------------------------------------------------------------------------------------
    def mousePressEvent(self, e) -> None:
        """Linke Taste: Strich beginnen."""
        if e.button() == Qt.LeftButton:
            self._anfang(e.position())
        else:
            super().mousePressEvent(e)

    def mouseMoveEvent(self, e) -> None:
        """Mit gedrückter linker Taste: weiterzeichnen."""
        if e.buttons() & Qt.LeftButton:
            self._weiter(e.position())

    def mouseReleaseEvent(self, e) -> None:
        """Linke Taste los: Strich fertig."""
        if e.button() == Qt.LeftButton:
            self._ende()

    # ---- Stift ----------------------------------------------------------------------------------------------------------------
    def tabletEvent(self, e) -> None:
        """Stift aufsetzen, ziehen, abheben; Bewegungen über der Fläche ohne Berührung zeichnen nicht."""
        t = e.type()
        if t == QEvent.TabletPress:
            self._anfang(e.position())
        elif t == QEvent.TabletMove:
            self._weiter(e.position())
        elif t == QEvent.TabletRelease:
            self._weiter(e.position())
            self._ende()
        e.accept()

    # ---- Touch ----------------------------------------------------------------------------------------------------------------
    def event(self, e) -> bool:
        """Touchscreen: der erste Finger zeichnet wie die Maus."""
        if e.type() not in _TOUCH:
            return super().event(e)
        punkte = e.points()
        if e.type() == QEvent.TouchBegin and punkte:
            self._finger = punkte[0].id()
            self._anfang(punkte[0].position())
        else:
            eigener = next((p for p in punkte if p.id() == self._finger), None)
            if eigener is not None:
                self._weiter(eigener.position())
            if e.type() in _TOUCH_ENDE or (eigener is not None and eigener.state() == QEventPoint.State.Released):
                self._ende()
        e.accept()
        return True

    # ---- Zeichnen ---------------------------------------------------------------------------------------------------------------
    def paintEvent(self, _e) -> None:
        """Weiße Fläche mit Rand, darauf die Striche mit runden Enden."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.fillRect(self.rect(), QColor(Farbe.PAPIER))
        p.setPen(self.palette().mid().color())
        p.drawRect(self.rect().adjusted(0, 0, -1, -1))
        p.setPen(QPen(self._farbe, self._staerke * BILDPUNKTE_JE_PUNKT, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.setBrush(Qt.NoBrush)
        for s in self._striche:
            if len(s) == 1:
                p.drawPoint(s[0])
                continue
            pfad = QPainterPath(s[0])
            for q in s[1:]:
                pfad.lineTo(q)
            p.drawPath(pfad)
