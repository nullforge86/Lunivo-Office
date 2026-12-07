"""Großer Knopf „Lesemodus beenden“, der im Lesemodus oben mittig über dem Fenster schwebt (Band und Seitenleiste sind dann ausgeblendet)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtWidgets import QPushButton
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_LESEENDEKNOPF, PADDING_LESEENDEKNOPF, RADIUS_KARTE, SCHRIFT_LESEENDEKNOPF


class LeseEndeKnopf(QPushButton):
    """Knopf zum Beenden des Lesemodus."""
    OBEN = 14

    def __init__(self, fenster, aktion):
        """Baut LeseEndeKnopf auf."""
        super().__init__("Lesemodus beenden", fenster)
        self.fenster = fenster
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumSize(*GROESSE_LESEENDEKNOPF)
        self.setToolTip("Zurück zum Bearbeiten (Strg+Umschalt+L)"); self.setAccessibleName("Lesemodus beenden")
        eigenschaft(self, rolle="lese_ende")
        self.clicked.connect(lambda: aktion())
        fenster.installEventFilter(self)
        self.hide()

    def zeigen(self, sichtbar: bool) -> None:
        """Knopf ein- oder ausblenden."""
        self.setVisible(sichtbar)
        if sichtbar:
            self.platzieren()

    def platzieren(self) -> None:
        """Knopf im Fenster zentrieren."""
        self.adjustSize()
        self.move((self.fenster.width() - self.width()) // 2, self.OBEN)
        self.raise_()

    def eventFilter(self, obj: QObject, e: QEvent) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        if self.isVisible() and e.type() == QEvent.Resize:
            self.platzieren()
        return False
