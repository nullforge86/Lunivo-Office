"""Speichern-Fenster, Dateiansichten: Modell, Symbole, Liste (Name, Geändert, Typ, Größe) und Kacheln im Stapel."""
from __future__ import annotations

from PySide6.QtCore import QDir, QEvent, QFileInfo, QObject, QSize, Qt
from PySide6.QtWidgets import QAbstractItemView, QFileIconProvider, QFileSystemModel, QHeaderView, QListView, QStackedWidget, QStyledItemDelegate, QTreeView

from vcl.oberflaeche.widgets.bausteine.abstaende import (BREITE_SPEICHERN_SPALTEN, GROESSE_SPEICHERN_KACHEL, HOEHE_KNOPF_GROSS, ICON_GROSS, ICON_SPEICHERN_KACHEL,
                                                SPALTEN_FLIESSLISTE)
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_leiste import symbol

_SPALTEN_GEAENDERT_TYP_GROESSE = (3, 2, 1)       # Spaltennummern des Dateimodells in der Reihenfolge der Breiten


class _DateiModell(QFileSystemModel):
    """Dateimodell mit deutschen Spaltenköpfen (Qt liefert sie sonst englisch)."""
    KOEPFE = {0: _t("speichern.name"), 1: _t("speichern.groesse"), 2: _t("speichern.typ"), 3: _t("speichern.geaendert")}

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        """Spaltenüberschriften der Dateiliste."""
        if orientation == Qt.Horizontal and role == Qt.DisplayRole and section in self.KOEPFE:
            return self.KOEPFE[section]
        return super().headerData(section, orientation, role)


class _Symbole(QFileIconProvider):
    """Ordner und Dateien mit denselben Liniensymbolen wie der Rest des Fensters."""

    def __init__(self):
        """Baut _Symbole auf."""
        super().__init__()
        self._ordner, self._datei = symbol("folder", ICON_GROSS), symbol("file", ICON_GROSS)

    def icon(self, info):
        """Symbol für Ordner und Dateien."""
        if isinstance(info, QFileInfo):
            return self._ordner if info.isDir() else self._datei
        return self._ordner


class _Zelle(QStyledItemDelegate):
    """Jeder Eintrag ist so groß wie die Rasterzelle der Liste; zu lange Namen enden mit „…“, statt in die nächste Spalte zu laufen."""

    def sizeHint(self, option, index) -> QSize:
        """Bevorzugte Größe."""
        return self.parent().gridSize()


class _GleicheSpalten(QObject):
    """Teilt die Breite einer Liste in gleich breite Spalten (Zellenhöhe wie eine Knopfzeile) und folgt jeder Größenänderung."""

    def __init__(self, ansicht: QListView, spalten: int):
        """Baut _GleicheSpalten auf."""
        super().__init__(ansicht)
        self._ansicht, self._spalten = ansicht, spalten
        ansicht.setItemDelegate(_Zelle(ansicht))
        ansicht.viewport().installEventFilter(self)
        self.anpassen()

    def anpassen(self) -> None:
        """Spaltenbreiten an die Ansicht anpassen."""
        frei = self._ansicht.viewport().width() - self._ansicht.verticalScrollBar().sizeHint().width()   # Qt hält Platz für die Bildlaufleiste frei und bräche sonst vor der letzten Spalte um
        zelle = QSize(max(1, frei // self._spalten), HOEHE_KNOPF_GROSS)
        if zelle != self._ansicht.gridSize():
            self._ansicht.setGridSize(zelle)
            self._ansicht.scheduleDelayedItemsLayout()

    def eventFilter(self, quelle, ereignis) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        if ereignis.type() == QEvent.Resize:
            self.anpassen()
        return False


class Ansichten:
    """``widget`` ist der Stapel; ``liste`` und ``kacheln`` zeigen dasselbe ``modell``."""

    def __init__(self, parent, angeklickt, doppelklick):
        """Baut Ansichten auf."""
        self.modell = _DateiModell(parent)
        self._symbole = _Symbole()
        self.modell.setIconProvider(self._symbole)
        self.modell.setFilter(QDir.AllDirs | QDir.Files | QDir.NoDotAndDotDot)
        self.modell.setNameFilterDisables(False)
        self.modell.setRootPath("")
        self.liste = QTreeView(); self.liste.setObjectName("sfListe"); self.liste.setModel(self.modell)
        self.liste.setRootIsDecorated(False); self.liste.setItemsExpandable(False); self.liste.setUniformRowHeights(True)
        self.liste.setSortingEnabled(True); self.liste.sortByColumn(0, Qt.AscendingOrder)
        self.liste.setSelectionMode(QAbstractItemView.SingleSelection)
        kopf = self.liste.header()
        kopf.moveSection(kopf.visualIndex(3), 1)                    # Name, Geändert, Typ, Größe
        kopf.moveSection(kopf.visualIndex(2), 2)
        kopf.setStretchLastSection(False)
        kopf.setSectionResizeMode(0, QHeaderView.Stretch)
        for spalte, breite in zip(_SPALTEN_GEAENDERT_TYP_GROESSE, BREITE_SPEICHERN_SPALTEN):
            kopf.setSectionResizeMode(spalte, QHeaderView.Interactive)
            kopf.resizeSection(spalte, breite)
        self.liste.setIconSize(QSize(ICON_GROSS, ICON_GROSS))
        self.kacheln = QListView(); self.kacheln.setObjectName("sfKacheln"); self.kacheln.setModel(self.modell)
        self.kacheln.setViewMode(QListView.IconMode); self.kacheln.setResizeMode(QListView.Adjust)
        self.kacheln.setGridSize(QSize(*GROESSE_SPEICHERN_KACHEL))
        self.kacheln.setIconSize(QSize(ICON_SPEICHERN_KACHEL, ICON_SPEICHERN_KACHEL)); self.kacheln.setWordWrap(True)
        self.widget = QStackedWidget(); self.widget.addWidget(self.liste); self.widget.addWidget(self.kacheln)
        for v in (self.liste, self.kacheln):
            v.clicked.connect(angeklickt)
            v.doubleClicked.connect(doppelklick)

    def als_fliessliste(self) -> None:
        """Die zweite Ansicht als fortlaufende Liste: Symbol und Name nebeneinander, Zeile für Zeile in gleich breiten Spalten, ohne Kopfzeile."""
        k = self.kacheln
        k.setViewMode(QListView.ListMode); k.setFlow(QListView.LeftToRight); k.setWrapping(True)
        k.setUniformItemSizes(True); k.setWordWrap(False)
        k.setIconSize(QSize(ICON_GROSS, ICON_GROSS))
        self._spalten = _GleicheSpalten(k, SPALTEN_FLIESSLISTE)

    def zeige(self, nr: int) -> None:
        """Liste oder Kacheln zeigen."""
        self.widget.setCurrentIndex(nr)

    def wurzel(self, pfad: str) -> None:
        """Angezeigten Ordner setzen."""
        idx = self.modell.index(pfad)
        self.liste.setRootIndex(idx)
        self.kacheln.setRootIndex(idx)

    def mehrfachwahl(self, geaendert) -> None:
        """Mehrfachauswahl erlauben."""
        for ansicht in (self.liste, self.kacheln):
            ansicht.setSelectionMode(QAbstractItemView.ExtendedSelection)
            ansicht.selectionModel().selectionChanged.connect(geaendert)
