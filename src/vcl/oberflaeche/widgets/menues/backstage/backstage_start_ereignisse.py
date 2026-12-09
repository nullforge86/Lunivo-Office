"""Startseite — Ereignisse: Doppelklick, Eingabetaste und rechte Maustaste an einem Dokument."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtWidgets import QWidget

from dashboard.werte import Dokumenteintrag

from .backstage_start_klappen import dokumentmenue


class _Oeffner(QObject):
    """Doppelklick oder Eingabetaste öffnet das Dokument; ein einfacher Klick wählt es nur aus."""

    def __init__(self, ziel: QWidget, aktion):
        """Hängt sich an ``ziel``."""
        super().__init__(ziel)
        self._aktion = aktion
        ziel.installEventFilter(self)

    def eventFilter(self, objekt, ereignis):
        """Öffnen auslösen."""
        taste = ereignis.type() == QEvent.KeyPress and ereignis.key() in (Qt.Key_Return, Qt.Key_Enter)
        if taste or ereignis.type() == QEvent.MouseButtonDblClick:
            self._aktion()
            return True
        return False


def dokument_verbinden(seite, k: QWidget, e: Dokumenteintrag) -> None:
    """Ereignisse anschließen und den Knopf für die Auswahl merken."""
    if e.vorhanden:
        _Oeffner(k, lambda: seite._dokument_oeffnen(e.pfad))
    k.setContextMenuPolicy(Qt.CustomContextMenu)
    k.customContextMenuRequested.connect(lambda punkt: dokumentmenue(seite, e, k.mapToGlobal(punkt)))
    seite._dokumentknoepfe[e.pfad] = k
