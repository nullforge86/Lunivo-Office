"""Kleine Worker-Hüllen für asynchrone KI-Aufträge."""
from __future__ import annotations

from PySide6.QtCore import QObject, QRunnable, Signal

from writer.funktionen.ki import ki_fehler


class ArbeitsSignale(QObject):
    """Signale, mit denen ein Hintergrundlauf sein Ergebnis meldet."""
    fertig = Signal(object, object)
    teil = Signal(int, str)


class _Lauf(QRunnable):
    """Führt eine KI-Anfrage im Hintergrund aus."""
    def __init__(self, auftrag, arbeit, sig):
        """Baut _Lauf auf."""
        super().__init__()
        self.auftrag, self.arbeit, self.sig = auftrag, arbeit, sig

    def run(self):
        """Anfrage ausführen und das Ergebnis oder den Fehler melden."""
        try:
            r = self.arbeit()
        except Exception as e:
            r = ki_fehler(f"Es hat nicht geklappt: {e}")
        try:
            self.sig.fertig.emit(self.auftrag, r)
        except RuntimeError:
            pass                                      # Empfänger wurde beim Schließen bereits freigegeben
