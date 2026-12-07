"""Piktogramm dialog: aus ``vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QDialog, QListWidget, QListWidgetItem
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.farben import VORGABE_SCHRIFT
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FENSTER_AUSWAHL, GROESSE_RASTER_SYMBOLE, ICON_VORSCHAU
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge_hilfen import _Farbknopf, _ok
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class PiktogrammDialog(PanelFaehig, QDialog):
    """Dialog zur Wahl eines Piktogramms."""
    def __init__(self, parent):
        """Baut PiktogrammDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Piktogramm einfügen")
        self.resize(*GROESSE_FENSTER_AUSWAHL)
        v = _spalte("standard", self)
        self.suche = zeilenfeld("frei", platzhalter="Suchen (englische Symbolnamen, z. B. heart, home, star)")
        v.addWidget(self.suche)
        self.liste = QListWidget(); self.liste.setViewMode(QListWidget.IconMode); self.liste.setIconSize(QSize(ICON_VORSCHAU, ICON_VORSCHAU))
        self.liste.setResizeMode(QListWidget.Adjust); self.liste.setGridSize(QSize(*GROESSE_RASTER_SYMBOLE))
        self.liste.setUniformItemSizes(True); self.liste.itemDoubleClicked.connect(lambda _: self.accept())
        v.addWidget(self.liste)
        self.farbe = _Farbknopf(VORGABE_SCHRIFT)
        fg = FormularGitter(); fg.zeile("Farbe:", self.farbe); v.addLayout(fg)
        v.addWidget(_ok(self))
        self.namen = sorted(symbole.katalog())
        self.suche.textChanged.connect(self._fuellen)
        self.farbe.clicked.connect(lambda: self._fuellen(self.suche.text()))
        self._fuellen("")

    def _fuellen(self, q):
        """Piktogramme nach Suchtext auflisten."""
        self.liste.clear()
        q = (q or "").lower().strip()
        for n in self.namen:
            if q and q not in n.lower():
                continue
            if self.liste.count() >= 240:
                break
            from PySide6.QtGui import QIcon
            it = QListWidgetItem(QIcon(QPixmap.fromImage(symbole.katalog_bild(n, 40, self.farbe.farbe))), n)
            it.setData(Qt.UserRole, n)
            self.liste.addItem(it)

    def ergebnis(self):
        """Gewähltes Piktogramm und Farbe."""
        it = self.liste.currentItem()
        return (it.data(Qt.UserRole), self.farbe.farbe) if it else (None, None)


class PiktogrammDialog(PanelFaehig, QDialog):
    """Dialog zur Wahl eines Piktogramms."""
    def __init__(self, parent):
        """Baut den Piktogrammdialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Piktogramm einfügen")
        self.resize(*GROESSE_FENSTER_AUSWAHL)
        v = _spalte("standard", self)
        self.suche = zeilenfeld("frei", platzhalter="Suchen (englische Symbolnamen, z. B. heart, home, star)")
        v.addWidget(self.suche)
        self.liste = QListWidget(); self.liste.setViewMode(QListWidget.IconMode); self.liste.setIconSize(QSize(ICON_VORSCHAU, ICON_VORSCHAU))
        self.liste.setResizeMode(QListWidget.Adjust); self.liste.setGridSize(QSize(*GROESSE_RASTER_SYMBOLE))
        self.liste.setUniformItemSizes(True); self.liste.itemDoubleClicked.connect(lambda _: self.accept())
        v.addWidget(self.liste)
        self.farbe = _Farbknopf(VORGABE_SCHRIFT)
        fg = FormularGitter(); fg.zeile("Farbe:", self.farbe); v.addLayout(fg)
        v.addWidget(_ok(self))
        self.namen = sorted(symbole.katalog())
        self.suche.textChanged.connect(self._fuellen)
        self.farbe.clicked.connect(lambda: self._fuellen(self.suche.text()))
        self._fuellen("")

    def _fuellen(self, q):
        """Piktogramme nach Suchtext auflisten."""
        self.liste.clear()
        q = (q or "").lower().strip()
        for n in self.namen:
            if q and q not in n.lower():
                continue
            if self.liste.count() >= 240:
                break
            from PySide6.QtGui import QIcon
            it = QListWidgetItem(QIcon(QPixmap.fromImage(symbole.katalog_bild(n, 40, self.farbe.farbe))), n)
            it.setData(Qt.UserRole, n)
            self.liste.addItem(it)

    def ergebnis(self):
        """Gewähltes Piktogramm und Farbe."""
        it = self.liste.currentItem()
        return (it.data(Qt.UserRole), self.farbe.farbe) if it else (None, None)
