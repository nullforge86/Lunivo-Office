"""Kleine Abfrage in der Seitenleiste: eine Frage, darunter eine Auswahl oder ein Textfeld, unten „Abbrechen“ und „OK“.

Ersatz für ``QInputDialog.getItem`` / ``getText``, die als freies Fenster über dem Text aufgingen. Gleiche Aufrufe, gleiche Rückgabe ``(Text, ok)``:

    n, ok = EingabeFenster.getItem(parent, "Zitierweise", "Zitierweise:", ["APA", "MLA"], aktuell=0)
    t, ok = EingabeFenster.getText(parent, "Seriendruckfeld", "Feldname:", text="Name")

Das Fenster ändert nichts selbst; der Aufrufer wertet das Ergebnis aus. Als ``PanelFaehig`` geht es in der rechten Seitenleiste auf (sonst als Fenster).
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import QCalendarWidget, QDialog, QLabel, QLineEdit, QListWidget, QListWidgetItem, QPlainTextEdit, QWidget

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import EINGABELISTE_ZUGABE_HOCH, HOEHE_EINGABELISTE_LEER
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_EINGABEFENSTER, HOEHE_EINGABEFELD, HOEHE_EINGABE_TEXT
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.rendering import textfelder as formular


class EingabeFenster(PanelFaehig, QDialog):
    """Frage mit Auswahlliste (``eintraege``) oder, ohne Einträge, mit einem Textfeld."""

    def __init__(self, parent, titel: str, frage: str, eintraege: list[str] | None = None, aktuell: int = 0, text: str = "",
                 kennwort: bool = False, mehrzeilig: bool = False, datum: QDate | None = None):
        """Baut EingabeFenster auf."""
        super().__init__(parent)
        self.setWindowTitle(titel)
        self._ist_liste = eintraege is not None
        self.kalender = None
        v = _spalte("standard", self)
        inhalt = QWidget(); g = FormularGitter(inhalt)
        f = QLabel(frage); f.setWordWrap(True)
        g.breit(f)
        if self._ist_liste:
            self.liste = QListWidget(); self.liste.setAccessibleName(titel)
            self.liste.setWordWrap(True); self.liste.setTextElideMode(Qt.ElideNone)
            self.liste.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
            for e in eintraege:
                self.liste.addItem(QListWidgetItem(e))
            self.liste.setCurrentRow(max(0, min(aktuell, self.liste.count() - 1)))
            zeilen = max(1, min(self.liste.count(), 8))
            self.liste.setMinimumHeight(self.liste.sizeHintForRow(0) * zeilen + EINGABELISTE_ZUGABE_HOCH if self.liste.count() else HOEHE_EINGABELISTE_LEER)
            self.liste.itemDoubleClicked.connect(lambda _i: self.accept())
            f.setBuddy(self.liste)
            g.breit(self.liste)
            self.feld = None
        elif datum is not None:
            self.kalender = QCalendarWidget(); self.kalender.setSelectedDate(datum); self.kalender.setAccessibleName(titel)
            self.kalender.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)      # ohne Wochennummern: passt in 300 px
            f.setBuddy(self.kalender)
            g.breit(self.kalender)
            self.feld = self.liste = None
        elif mehrzeilig:
            self.feld = QPlainTextEdit(text); self.feld.setMinimumHeight(HOEHE_EINGABE_TEXT); self.feld.setAccessibleName(titel)
            self.feld.selectAll()
            f.setBuddy(self.feld)
            g.breit(self.feld)
            self.liste = None
        else:
            self.feld = zeilenfeld("frei", text)
            if kennwort:
                self.feld.setEchoMode(QLineEdit.Password)
            self.feld.setMinimumHeight(HOEHE_EINGABEFELD); self.feld.setAccessibleName(titel); self.feld.selectAll()
            self.feld.returnPressed.connect(self.accept)
            f.setBuddy(self.feld)
            g.breit(self.feld)
            self.liste = None
        v.addWidget(inhalt)
        fussleiste(self, v)
        self.resize(BREITE_EINGABEFENSTER, 0)

    def wert(self) -> str:
        """Der gewählte Eintrag oder der getippte Text."""
        if self._ist_liste:
            it = self.liste.currentItem()
            return it.text() if it is not None else ""
        if self.kalender is not None:
            return self.kalender.selectedDate().toString(Qt.ISODate)
        return self.feld.toPlainText() if isinstance(self.feld, QPlainTextEdit) else self.feld.text()

    @staticmethod
    def getItem(parent, titel: str, frage: str, eintraege: list[str], aktuell: int = 0, bearbeitbar: bool = False) -> tuple[str, bool]:
        """Wie ``QInputDialog.getItem``; (``bearbeitbar`` gibt es nicht — Auswahl nur aus der Liste)."""
        d = EingabeFenster(parent, titel, frage, list(eintraege), aktuell)
        ok = bool(d.exec()) and d.liste.currentItem() is not None
        return (d.wert() if ok else ""), ok

    @staticmethod
    def getText(parent, titel: str, frage: str, text: str = "", kennwort: bool = False) -> tuple[str, bool]:
        """Wie ``QInputDialog.getText``; ``kennwort=True`` zeigt Punkte statt der Zeichen."""
        d = EingabeFenster(parent, titel, frage, None, text=text, kennwort=kennwort)
        ok = bool(d.exec())
        return (d.wert() if ok else ""), ok

    @staticmethod
    def getMultiLineText(parent, titel: str, frage: str, text: str = "") -> tuple[str, bool]:
        """Wie ``QInputDialog.getMultiLineText``."""
        d = EingabeFenster(parent, titel, frage, None, text=text, mehrzeilig=True)
        ok = bool(d.exec())
        return (d.wert() if ok else ""), ok

    @staticmethod
    def getDatum(parent, titel: str, frage: str = "Datum:", datum: QDate | None = None) -> tuple[QDate, bool]:
        """Ein Datum aus dem Kalender wählen; Rückgabe ``(QDate, ok)``."""
        d = EingabeFenster(parent, titel, frage, None, datum=datum if datum is not None and datum.isValid() else QDate.currentDate())
        ok = bool(d.exec())
        return d.kalender.selectedDate(), ok

    @staticmethod
    def zeigeAuswahl(parent, optionen: list[str], global_pos, gewaehlt) -> None:
        """Auswahlfeld im Text: Liste der Möglichkeiten an ``global_pos``; ein Eintrag ruft ``gewaehlt(eintrag)``."""
        menu = MenueListe(parent)
        for o in optionen:
            menu.eintrag(o, lambda o=o: gewaehlt(o))
        if not menu.isEmpty():
            menu.exec(global_pos)


def _beim_editor_anmelden() -> None:
    """Der Editor fragt über ``formular.eingabe_anbieter``; er kennt die Oberfläche nicht, hier wird ihm dieses Fenster mitgegeben."""
    formular.eingabe_anbieter = EingabeFenster


_beim_editor_anmelden()
