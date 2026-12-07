"""Texttools ▸ Navigation zwischen den Textobjekten des Dokuments (WordArt und Textfelder)."""
from __future__ import annotations

from writer.anbindung import text_arten


class TextToolsNavigation:
    """Befehle „Navigation“ des Reiters „Textwerkzeuge“."""
    def _tt_gehe(self, richtung: int) -> None:
        """Das vorige/nächste WordArt oder Textfeld des Dokuments markieren (am Ende springt es an den Anfang)."""
        e = self.ed
        if not e:
            return
        schluessel = [key for key, a, *_r in e._frei_liste() if a.get("art") in text_arten()]
        if not schluessel:
            self.w.lbl_msg.setText("Im Dokument gibt es kein WordArt und kein Textfeld.")
            return
        jetzt = getattr(e, "_frei_sel", None)
        i = schluessel.index(jetzt) + richtung if jetzt in schluessel else (0 if richtung > 0 else -1)
        e._frei_sel = schluessel[i % len(schluessel)]
        e.ansicht.update()
        self.w._sync_format()

    def ttVoriges(self, k=None):
        """Bedienaktion »tt Voriges«."""
        self._tt_gehe(-1)

    def ttNaechstes(self, k=None):
        """Bedienaktion »tt Naechstes«."""
        self._tt_gehe(1)
