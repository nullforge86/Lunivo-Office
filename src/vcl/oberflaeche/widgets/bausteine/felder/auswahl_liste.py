"""Auswahlliste mit Rahmen und hohen Zeilen — der eine Baustein für „Eintrag aus einer Liste wählen“ (Sprachen, Stimmen).

    liste = AuswahlListe([("de", "Deutsch"), ("en", "Englisch")])        # (Wert, Anzeigetext)
    liste.currentData()

Bedienbar wie eine Auswahl: ``currentData()``, ``currentText()``, ``setCurrentText()``, ``findData()``, ``setCurrentIndex()``.
Rahmen und Zeilenhöhe kommen aus dem Thema (``als_karte(…, "liste")``).
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidget, QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.farben import als_karte
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_REITER


class AuswahlListe(QListWidget):
    """Liste mit der Schnittstelle eines Auswahlfelds."""
    def __init__(self, eintraege: list[tuple[str, str]], mindesthoehe: int = HOEHE_LISTE_REITER):
        """Baut AuswahlListe auf."""
        super().__init__()
        for daten, text in eintraege:
            it = QListWidgetItem(text); it.setData(Qt.UserRole, daten); self.addItem(it)
        als_karte(self, "liste")
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setMinimumHeight(mindesthoehe)

    def currentData(self):
        """Daten des gewählten Eintrags."""
        it = self.currentItem()
        return it.data(Qt.UserRole) if it else None

    def currentText(self) -> str:
        """Text des gewählten Eintrags."""
        it = self.currentItem()
        return it.text() if it else ""

    def findData(self, daten) -> int:
        """Index des Eintrags mit den Daten."""
        return next((i for i in range(self.count()) if self.item(i).data(Qt.UserRole) == daten), -1)

    def setCurrentIndex(self, i: int) -> None:
        """Eintrag am Index wählen."""
        self.setCurrentRow(i)
        if 0 <= i < self.count():
            self.scrollToItem(self.item(i))

    def setCurrentText(self, text: str) -> None:
        """Eintrag mit dem Text wählen."""
        self.setCurrentIndex(next((i for i in range(self.count()) if self.item(i).text() == text), -1))
