"""Zustände der Knöpfe im Kontext-Reiter „Texttools“ (Qt-frei): gedrückt (``an_tt…``), gelesen aus den Angaben des markierten Textobjekts.

``self._wa()`` liefert die Angaben des markierten WordArt oder Textfelds, ``self.tt_art()`` seine Art."""
from __future__ import annotations


class TextToolsZustaende:
    """Zustände der Bedienelemente der Textwerkzeuge."""
    def an_ttFett(self):
        """Schaltzustand von »tt Fett«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("fett", self.tt_art() == "wordart"))

    def an_ttKursiv(self):
        """Schaltzustand von »tt Kursiv«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("kursiv", False))

    def an_ttUnter(self):
        """Schaltzustand von »tt Unter«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("unter"))

    def an_ttDurch(self):
        """Schaltzustand von »tt Durch«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("durch"))

    def an_ttHoch(self):
        """Schaltzustand von »tt Hoch«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("hoch"))

    def an_ttTief(self):
        """Schaltzustand von »tt Tief«: Wahr, wenn eingeschaltet."""
        return bool(self._wa().get("tief"))

    def an_ttPunkte(self):
        """Schaltzustand von »tt Punkte«: Wahr, wenn eingeschaltet."""
        return self._tt_liste_ist(True)

    def an_ttZahlen(self):
        """Schaltzustand von »tt Zahlen«: Wahr, wenn eingeschaltet."""
        return self._tt_liste_ist(False)

    def an_ttLinks(self):
        """Schaltzustand von »tt Links«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr", "links") == "links"

    def an_ttMitte(self):
        """Schaltzustand von »tt Mitte«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr") == "mitte"

    def an_ttRechts(self):
        """Schaltzustand von »tt Rechts«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr") == "rechts"

    def an_ttBlock(self):
        """Schaltzustand von »tt Block«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr") == "block"

    def an_ttVerteilt(self):
        """Schaltzustand von »tt Verteilt«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr") == "verteilt"

    def an_ttFormatUebertragen(self):
        """Schaltzustand von »tt Format Uebertragen«: Wahr, wenn eingeschaltet."""
        return getattr(self, "_tt_pinsel", None) is not None
