"""Datum dialog: aus ``vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QLabel, QListWidget, QListWidgetItem
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.rendering.formen.bedienung import datum_feldanweisung, datum_text, DATUM_SPRACHEN


class DatumDialog(PanelFaehig, QDialog):
    """Wie die Vorlage: links „Verfügbare Formate“, rechts „Sprache“, darunter „Automatisch aktualisieren“ (dann als Datumsfeld)."""

    def __init__(self, parent, sprache: str = "de_DE"):
        """Baut DatumDialog auf."""
        super().__init__(parent)
        from PySide6.QtWidgets import QCheckBox
        self.setWindowTitle("Datum und Uhrzeit")
        v = _spalte("standard", self)
        g = FormularGitter(); v.addLayout(g)
        self.liste = QListWidget(); self.liste.setAccessibleName("Verfügbare Formate")
        self.sprache = Auswahlfeld(); self.sprache.setAccessibleName("Sprache")
        for k, (t, _f) in DATUM_SPRACHEN.items():
            self.sprache.addItem(t, k)
        self.sprache.setCurrentIndex(max(0, self.sprache.findData(sprache)))
        self.auto = haken("standard", "&Automatisch aktualisieren")
        self.auto.setToolTip("Das Datum wird als Feld gespeichert; Textprogramme rechnen es beim Öffnen neu (in DOCX).")
        t1 = QLabel("&Verfügbare Formate:"); t1.setBuddy(self.liste)
        t2 = QLabel("&Sprache:"); t2.setBuddy(self.sprache)
        g.zeile(t1, self.liste)
        g.zeile(t2, self.sprache)
        g.breit(self.auto)
        fussleiste(self, v)
        self.sprache.currentIndexChanged.connect(self._fuellen)
        self.liste.itemDoubleClicked.connect(lambda _: self.accept())
        self._fuellen()

    def _loc(self) -> str:
        """Gewählte Sprache."""
        return self.sprache.currentData()

    def _fuellen(self, *_):
        """Datumsformate auflisten."""
        self.liste.clear()
        for fmt in DATUM_SPRACHEN[self._loc()][1]:
            it = QListWidgetItem(datum_text(fmt, self._loc())); it.setData(Qt.UserRole, fmt); self.liste.addItem(it)
        self.liste.setCurrentRow(0)

    def ergebnis(self) -> str:
        """Gewählter Datumstext."""
        it = self.liste.currentItem()
        return it.text() if it else ""

    def feldanweisung(self) -> str | None:
        """Bei „Automatisch aktualisieren“ die Feldanweisung (DATE/TIME), sonst None."""
        it = self.liste.currentItem()
        return datum_feldanweisung(it.data(Qt.UserRole)) if it and self.auto.isChecked() else None


class DatumDialog(PanelFaehig, QDialog):
    """Wie die Vorlage: links „Verfügbare Formate“, rechts „Sprache“, darunter „Automatisch aktualisieren“ (dann als Datumsfeld)."""

    def __init__(self, parent, sprache: str = "de_DE"):
        """Baut den Datumsdialog auf."""
        super().__init__(parent)
        from PySide6.QtWidgets import QCheckBox
        self.setWindowTitle("Datum und Uhrzeit")
        v = _spalte("standard", self)
        g = FormularGitter(); v.addLayout(g)
        self.liste = QListWidget(); self.liste.setAccessibleName("Verfügbare Formate")
        self.sprache = Auswahlfeld(); self.sprache.setAccessibleName("Sprache")
        for k, (t, _f) in DATUM_SPRACHEN.items():
            self.sprache.addItem(t, k)
        self.sprache.setCurrentIndex(max(0, self.sprache.findData(sprache)))
        self.auto = haken("standard", "&Automatisch aktualisieren")
        self.auto.setToolTip("Das Datum wird als Feld gespeichert; Textprogramme rechnen es beim Öffnen neu (in DOCX).")
        t1 = QLabel("&Verfügbare Formate:"); t1.setBuddy(self.liste)
        t2 = QLabel("&Sprache:"); t2.setBuddy(self.sprache)
        g.zeile(t1, self.liste)
        g.zeile(t2, self.sprache)
        g.breit(self.auto)
        fussleiste(self, v)
        self.sprache.currentIndexChanged.connect(self._fuellen)
        self.liste.itemDoubleClicked.connect(lambda _: self.accept())
        self._fuellen()

    def _loc(self) -> str:
        """Gewählte Sprache."""
        return self.sprache.currentData()

    def _fuellen(self, *_):
        """Datumsformate auflisten."""
        self.liste.clear()
        for fmt in DATUM_SPRACHEN[self._loc()][1]:
            it = QListWidgetItem(datum_text(fmt, self._loc())); it.setData(Qt.UserRole, fmt); self.liste.addItem(it)
        self.liste.setCurrentRow(0)

    def ergebnis(self) -> str:
        """Gewählter Datumstext."""
        it = self.liste.currentItem()
        return it.text() if it else ""

    def feldanweisung(self) -> str | None:
        """Bei „Automatisch aktualisieren“ die Feldanweisung (DATE/TIME), sonst None."""
        it = self.liste.currentItem()
        return datum_feldanweisung(it.data(Qt.UserRole)) if it and self.auto.isChecked() else None
