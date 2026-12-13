"""Angepasste reiter: aus ``vcl.oberflaeche.widgets.bausteine.zustaende.formular_gitter`` herausgelöst."""
from __future__ import annotations
from PySide6.QtCore import QSize
from PySide6.QtWidgets import QTabWidget, QSizePolicy, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_UNTER_REITER
from vcl.oberflaeche.widgets.bausteine.felder.flache_reiter_leiste import HAUPT, FlacheReiterLeiste


class AngepassteReiter(QTabWidget):
    """Reiter, deren Höhe dem gewählten Reiter folgt (ein ``QTabWidget`` richtet sich sonst nach dem höchsten und lässt kürzeren Reitern leeren Platz)."""
    gleich_hoch = False                                       # True: alle Reiter so hoch wie der höchste (eine Knopfzeile darunter springt beim Wechsel nicht)

    def __init__(self, parent: QWidget | None = None):
        """Baut AngepassteReiter auf."""
        super().__init__(parent)
        self.setTabBar(FlacheReiterLeiste(HAUPT))          # EINE Reiterleiste für alle Fenster: flach, die Beschriftung bricht um, nichts wird abgeschnitten
        self.currentChanged.connect(self._aktuelle_seite)
        self.setUsesScrollButtons(False)

    def _aktuelle_seite(self, _i: int = 0) -> None:
        """Nur die gewählte Seite bestimmt die Höhe: die anderen zählen für das Layout nicht mit (sonst bleibt unter kürzeren Reitern leerer Platz)."""
        for k in range(self.count()):
            w = self.widget(k)
            sp = w.sizePolicy()
            sp.setVerticalPolicy(QSizePolicy.Preferred if self.gleich_hoch or k == self.currentIndex() else QSizePolicy.Ignored)
            w.setSizePolicy(sp)
        self.updateGeometry()
        e = self.parentWidget()
        while e is not None:                                      # die Layouts darüber merken sich sonst die Höhe des vorigen Reiters
            if e.layout() is not None:
                e.layout().invalidate()
            e = e.parentWidget()

    def tabInserted(self, index: int) -> None:
        """Größe nach dem Einfügen eines Reiters anpassen."""
        super().tabInserted(index)
        self._aktuelle_seite()
        self.tabBar().setTabToolTip(index, self.tabText(index))

    def _seiten(self) -> list:
        """Die Seiten, die die Höhe bestimmen: die gewählte oder (``gleich_hoch``) alle."""
        if self.gleich_hoch:
            return [self.widget(k) for k in range(self.count())]
        return [w for w in (self.currentWidget(),) if w is not None]

    def _mass(self, minimum: bool) -> QSize:
        """Größe nach der aktuellen Seite (oder der höchsten)."""
        seiten = self._seiten()
        if not seiten:
            return super().minimumSizeHint() if minimum else super().sizeHint()
        ws = QSize(self.currentWidget().minimumSizeHint() if minimum else self.currentWidget().sizeHint())
        h = 0
        for w in seiten:
            hw = max((w.minimumSizeHint() if minimum else w.sizeHint()).height(), w.minimumHeight())   # ein Reiter mit fester Höhe (zum Beispiel Kachelraster) gilt mit dieser
            if w.maximumHeight() < 16777215:
                hw = min(hw, w.maximumHeight())
            h = max(h, hw)
        ws = QSize(ws.width(), h)
        tb = self.tabBar().sizeHint()
        return QSize(ws.width() + 6, ws.height() + tb.height() + 8 + ABSTAND_UNTER_REITER)               # die Leiste kürzt ihre Namen, sie bestimmt die Breite nicht

    def hasHeightForWidth(self) -> bool:
        """Die Höhe hängt von der Breite ab."""
        return any(w.hasHeightForWidth() for w in self._seiten())

    def heightForWidth(self, breite: int) -> int:
        """Die Höhe der gewählten Seite (oder der höchsten) bei dieser Breite (Seiten aus ``FormularGitter`` brechen um): so bleibt unter kürzeren Reitern kein leerer Platz."""
        tb = self.tabBar().sizeHint()
        h = max((w.heightForWidth(max(1, breite - 6)) if w.hasHeightForWidth() else w.sizeHint().height()) for w in self._seiten())
        return h + tb.height() + 8 + ABSTAND_UNTER_REITER

    def sizeHint(self) -> QSize:
        """Bevorzugte Größe."""
        return self._mass(False)

    def minimumSizeHint(self) -> QSize:
        """Kleinste sinnvolle Größe."""
        return self._mass(True)
