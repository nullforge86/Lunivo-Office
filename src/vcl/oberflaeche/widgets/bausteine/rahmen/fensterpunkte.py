"""Die Fensterknöpfe oben rechts, so wie das System sie eingestellt hat.

Reihenfolge und Bilder kommen aus dem Fenstermanager (``system.plattform``: ``button-layout`` und Fensterthema); in
``ressourcen/daten/fensterknoepfe.json`` stehen nur Zuordnung zu Aktion und Text. Hat das Fensterthema keine Knopfbilder, werden die Symbole
des Symbolthemas in der Farbe der Palette gezeichnet. Maße kommen aus den zentralen Quellen."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPalette, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QToolTip, QWidget

import vcl.oberflaeche.widgets.bausteine.skalierung as daten
from writer.hauptfenster import knopf_ebenen, knopf_reihenfolge
from vcl.oberflaeche.widgets.bausteine.rahmen.fensterpunkte_aktionen import AKTIONEN
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_FENSTERPUNKTE, GROESSE_FENSTERPUNKT, RAND_FENSTERPUNKTE


class Fensterpunkte(QWidget):
    """Knöpfe zum Minimieren, Maximieren und Schließen des Fensters (Hauptfenster und rahmenlose Dialoge)."""
    def __init__(self, fenster, funktionen: tuple[str, ...] | None = None):
        """Baut Fensterpunkte auf; ``funktionen`` (z. B. ``("maximize", "close")``) beschränkt die Knöpfe, ``None`` = alle."""
        super().__init__(fenster)
        self.fenster = fenster
        alle = [k for k in daten.lade("fensterknoepfe").get("knoepfe", []) if funktionen is None or k["funktion"] in funktionen]
        nach_funktion = {k["funktion"]: k for k in alle}
        gewaehlt = [nach_funktion[f] for f in knopf_reihenfolge() if f in nach_funktion]
        self.knoepfe = gewaehlt or alle                       # ohne Systemeinstellung: Reihenfolge der Datei
        self.setObjectName("fensterPunkte")
        self.setMouseTracking(True)
        self._ueber = False
        self._unter = -1                                      # Knopf unter dem Zeiger, -1 = keiner
        bilder = [b for b in (self._bild(k, "normal") for k in self.knoepfe) if b is not None]
        self._zelle = max([b.width() / b.devicePixelRatio() for b in bilder], default=GROESSE_FENSTERPUNKT)
        n = len(self.knoepfe)
        links, _oben, rechts, _unten = RAND_FENSTERPUNKTE
        self.setFixedWidth(n * self._zelle + max(0, n - 1) * ABSTAND_FENSTERPUNKTE + links + rechts)

    def _bild(self, k, zustand: str) -> QPixmap | None:
        """Knopf so, wie das Fensterthema des Systems ihn zeichnet (Ebenen übereinander, je nach Bedarf eingefärbt); ``None`` ohne Thema."""
        ebenen = knopf_ebenen(k["funktion"], zustand, self.fenster.isActiveWindow(), self.fenster.isMaximized())
        if not ebenen:
            return None
        dpr = self.devicePixelRatioF()
        bild = None
        for pfad, farbe in ebenen:
            if pfad.endswith(".svg"):
                renderer = QSvgRenderer(pfad)
                ebene = QPixmap((renderer.defaultSize() * dpr))
                ebene.fill(Qt.transparent)
                maler = QPainter(ebene)
                renderer.render(maler)
                maler.end()
            else:
                ebene = QPixmap(pfad)
            if ebene.isNull():
                continue
            if farbe:
                maler = QPainter(ebene)
                maler.setCompositionMode(QPainter.CompositionMode_SourceIn)
                maler.fillRect(ebene.rect(), QColor(farbe))
                maler.end()
            ebene.setDevicePixelRatio(dpr if pfad.endswith(".svg") else ebene.devicePixelRatio())
            if bild is None:
                bild = ebene
            else:
                maler = QPainter(bild)
                maler.drawPixmap(0, 0, ebene)
                maler.end()
        return bild

    def _symbol(self, k) -> QIcon:
        """Symbol des Knopfes je nach Fensterzustand."""
        alt = k.get("symbol_alt")
        return QIcon.fromTheme(alt if alt and self.fenster.isMaximized() else k["symbol"])

    def _mitte(self, i: int) -> QPointF:
        """Mittelpunkt des Knopfes."""
        x = RAND_FENSTERPUNKTE[0] + i * (self._zelle + ABSTAND_FENSTERPUNKTE) + self._zelle / 2
        return QPointF(x, self.height() / 2)

    def _knopf_bei(self, pos) -> int:
        """Index des Knopfes an der Position."""
        halb = (self._zelle + ABSTAND_FENSTERPUNKTE) / 2
        for i in range(len(self.knoepfe)):
            if abs(pos.x() - self._mitte(i).x()) <= halb:
                return i
        return -1

    def _text(self, k) -> str:
        """Hinweistext des Knopfes."""
        alt = k.get("text_alt")
        return daten.text(alt if alt and self.fenster.isMaximized() else k["text"])

    def enterEvent(self, ev) -> None:
        """Reagiert, wenn die Maus das Widget betritt."""
        self._ueber = True
        self.update()

    def leaveEvent(self, ev) -> None:
        """Reagiert, wenn die Maus das Widget verlässt."""
        self._ueber = False
        self._unter = -1
        self.update()

    def mouseMoveEvent(self, ev) -> None:
        """Reagiert auf Mausbewegungen."""
        i = self._knopf_bei(ev.position())
        if i != self._unter:
            self._unter = i
            self.update()

    def event(self, ev) -> bool:
        """Zeigt den Hinweistext des Knopfes unter der Maus."""
        if ev.type() == QEvent.ToolTip:
            i = self._knopf_bei(ev.pos())
            if i >= 0:
                QToolTip.showText(ev.globalPos(), self._text(self.knoepfe[i]), self)
                return True
            QToolTip.hideText()
            return True
        return super().event(ev)

    def mousePressEvent(self, ev) -> None:
        """Reagiert auf das Drücken einer Maustaste."""
        i = self._knopf_bei(ev.position()) if ev.button() == Qt.LeftButton else -1
        if i >= 0:
            AKTIONEN[self.knoepfe[i]["aktion"]](self.fenster)

    def paintEvent(self, ev) -> None:
        """Zeichnet das Widget."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setRenderHint(QPainter.SmoothPixmapTransform, True)
        gruppe = QPalette.Active if self.fenster.isActiveWindow() else QPalette.Disabled
        schrift = self.palette().color(gruppe, QPalette.WindowText)
        for i, k in enumerate(self.knoepfe):
            m = self._mitte(i)
            bild = self._bild(k, "prelight" if i == self._unter else "normal")
            if bild is None:                                  # Fensterthema ohne Knopfbilder: Symbol des Symbolthemas
                bild = self._symbol(k).pixmap(GROESSE_FENSTERPUNKT, GROESSE_FENSTERPUNKT)
                q = QPainter(bild)
                q.setCompositionMode(QPainter.CompositionMode_SourceIn)
                q.fillRect(bild.rect(), schrift)
                q.end()
            breite, hoehe = bild.width() / bild.devicePixelRatio(), bild.height() / bild.devicePixelRatio()
            p.drawPixmap(QRectF(m.x() - breite / 2, m.y() - hoehe / 2, breite, hoehe), bild, QRectF(bild.rect()))
        p.end()
