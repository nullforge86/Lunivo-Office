"""Dokumentreiter ganz oben (mit „+“) und der Stapel der Dokumente darunter."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QEvent, QObject, Qt, Signal
from PySide6.QtWidgets import QStackedWidget, QTabBar, QToolButton, QWidget
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.felder import UeberlaufLeiste
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.rahmen import kopf_symbolfarbe
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, ICON_NORMAL, RAND_DOKUMENTREITER


class DocTabs(QObject):
    """Wie ein QTabWidget, nur dass Reiterleiste und Inhalt getrennt eingebaut werden."""
    currentChanged = Signal(int)
    tabCloseRequested = Signal(int)
    newRequested = Signal()
    kontextGewuenscht = Signal(int, object)      # (Reiter, globale Position)

    def __init__(self):
        """Baut DocTabs auf."""
        super().__init__()
        self.bar = UeberlaufLeiste()
        self.bar.setObjectName("dokReiter")
        self.bar.setTabsClosable(True)
        self.bar.setMovable(True)
        self.bar.setExpanding(False)
        self.bar.setDocumentMode(True)
        self.bar.setDrawBase(False)
        self.stack = QStackedWidget()
        self.leiste = QWidget()
        self.leiste.setObjectName("dokLeiste")
        h = _reihe("leiste", self.leiste)
        h.addWidget(self.bar)
        plus = werkzeugknopf("standard", symbol="plus", symbolfarbe=kopf_symbolfarbe(), tooltip="Neues Dokument (Strg+N)", aktion=self.newRequested.emit)
        h.addWidget(plus)
        h.addStretch(1)
        self.bar.platz = lambda: self.leiste.width() - h.contentsMargins().left() - h.contentsMargins().right() - plus.sizeHint().width() - 2 * h.spacing()
        self.leiste.installEventFilter(self)                                  # Größe der Leiste geändert: Überlauf neu verteilen
        self._w: list[QWidget] = []
        self.bar.currentChanged.connect(self._bar_changed)
        self.bar.tabCloseRequested.connect(self.tabCloseRequested)
        self.bar.tabMoved.connect(self._moved)
        self.bar.setContextMenuPolicy(Qt.CustomContextMenu)
        self.bar.customContextMenuRequested.connect(
            lambda p: self.kontextGewuenscht.emit(self.bar.tabAt(p), self.bar.mapToGlobal(p)))

    def eventFilter(self, obj, ev):
        """Fängt Ereignisse der überwachten Objekte ab."""
        if obj is self.leiste and ev.type() == QEvent.Resize:
            self.bar.neu_verteilen()
        return False

    def _moved(self, von, nach):
        """Reihenfolge nach dem Verschieben nachführen."""
        self._w.insert(nach, self._w.pop(von))

    def _bar_changed(self, i):
        """Zum gewählten Dokument wechseln."""
        if 0 <= i < len(self._w):
            self.stack.setCurrentWidget(self._w[i])
        self.currentChanged.emit(i)

    def addTab(self, w: QWidget, title: str) -> int:
        """Dokumentreiter hinzufügen."""
        self._w.append(w)
        self.stack.addWidget(w)
        i = self.bar.addTab(title)
        for seite in (QTabBar.RightSide, QTabBar.LeftSide):                  # Qt beschriftet den Schließen-Knopf englisch
            k = self.bar.tabButton(i, seite)
            if k is not None:
                k.setToolTip("Dokument schließen"); k.setAccessibleName("Dokument schließen")
        return i

    def count(self):
        """Anzahl der Reiter."""
        return len(self._w)
    def widget(self, i):
        """Inhalt des Reiters."""
        return self._w[i] if 0 <= i < len(self._w) else None
    def currentIndex(self):
        """Index des aktiven Reiters."""
        return self.bar.currentIndex()
    def currentWidget(self):
        """Inhalt des aktiven Reiters."""
        return self.widget(self.bar.currentIndex())
    def setCurrentIndex(self, i):
        """Reiter nach Index aktivieren."""
        self.bar.setCurrentIndex(i)
    def setCurrentWidget(self, w):
        """Reiter nach Inhalt aktivieren."""
        self.bar.setCurrentIndex(self._w.index(w))
    def setTabText(self, i, t):
        """Beschriftung setzen."""
        self.bar.setTabText(i, t)
    def setTabIcon(self, i, icon):
        """Symbol setzen."""
        self.bar.setTabIcon(i, icon)
    def tabText(self, i):
        """Beschriftung des Reiters."""
        return self.bar.tabText(i)
    def setTabToolTip(self, i, t):
        """Tooltip setzen."""
        self.bar.setTabToolTip(i, t)

    def removeTab(self, i: int) -> None:
        """Reiter entfernen."""
        w = self._w.pop(i)
        self.bar.removeTab(i)
        self.stack.removeWidget(w)
