"""Reiter „Schreibhilfe“: die Zustände der Knöpfe (eingerastet)."""
from __future__ import annotations


class PruefenZustaende:
    """Zustände des Reiters Überprüfen."""
    def an_wellen(self):
        """Schaltzustand von »wellen«: Wahr, wenn eingeschaltet."""
        return self.w.assistant.an("wellen")

    def an_vorhersage(self):
        """Schaltzustand von »vorhersage«: Wahr, wenn eingeschaltet."""
        return self.w.assistant.an("vorhersage")

    def an_autokorrektur(self):
        """Schaltzustand von »autokorrektur«: Wahr, wenn eingeschaltet."""
        return self.w.assistant.an("autokorr")

    def an_zeilenfokus(self):
        """Schaltzustand von »zeilenfokus«: Wahr, wenn eingeschaltet."""
        return bool(self.ed) and self.ed.zeilenfokus

    def an_bearbeitungSperren(self):
        """Schaltzustand von »bearbeitung Sperren«: Wahr, wenn eingeschaltet."""
        t = self.w.current_tab()
        return bool(t and getattr(t, "gesperrt", False))

    def an_lesemodus(self):
        """Schaltzustand von »lesemodus«: Wahr, wenn eingeschaltet."""
        return self.w.lesemodus

    def an_vollbild(self):
        """Schaltzustand von »vollbild«: Wahr, wenn eingeschaltet."""
        return self.w.isFullScreen()
