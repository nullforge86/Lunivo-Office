"""Band „Überprüfen“: die Zustände der Knöpfe (eingerastet)."""
from __future__ import annotations


class PruefenZustaende:
    def an_wellen(self): return self.w.assistant.an("wellen")

    def an_vorhersage(self): return self.w.assistant.an("vorhersage")

    def an_autokorrektur(self): return self.w.assistant.an("autokorr")

    def an_zeilenfokus(self): return bool(self.ed) and self.ed.zeilenfokus

    def an_bearbeitungSperren(self):
        t = self.w.current_tab()
        return bool(t and getattr(t, "gesperrt", False))

    def an_lesemodus(self): return self.w.lesemodus

    def an_vollbild(self): return self.w.isFullScreen()
