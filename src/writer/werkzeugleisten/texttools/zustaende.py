"""Zustände (``an_tt…``) für Start ▸ Aufzählung, Nummerierung und Verteilt bei gewähltem Textobjekt, gelesen aus dessen Angaben.

``self._wa()`` liefert die Angaben des markierten WordArt oder Textfelds, ``self.tt_art()`` seine Art."""
from __future__ import annotations


class TextToolsZustaende:
    """Zustände der Bedienelemente der Textwerkzeuge."""
    def an_ttPunkte(self):
        """Schaltzustand von »tt Punkte«: Wahr, wenn eingeschaltet."""
        return self._tt_liste_ist(True)

    def an_ttZahlen(self):
        """Schaltzustand von »tt Zahlen«: Wahr, wenn eingeschaltet."""
        return self._tt_liste_ist(False)

    def an_ttVerteilt(self):
        """Schaltzustand von »tt Verteilt«: Wahr, wenn eingeschaltet."""
        return self._wa().get("ausr") == "verteilt"
