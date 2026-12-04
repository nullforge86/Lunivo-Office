"""Zustände der Knöpfe im Kontext-Reiter „Texttools“ (Qt-frei): gedrückt (``an_tt…``), gelesen aus den Angaben des markierten Textobjekts.

``self._wa()`` liefert die Angaben des markierten WordArt oder Textfelds, ``self.tt_art()`` seine Art."""
from __future__ import annotations


class TextToolsZustaende:
    def an_ttFett(self): return bool(self._wa().get("fett", self.tt_art() == "wordart"))

    def an_ttKursiv(self): return bool(self._wa().get("kursiv", False))

    def an_ttUnter(self): return bool(self._wa().get("unter"))

    def an_ttDurch(self): return bool(self._wa().get("durch"))

    def an_ttHoch(self): return bool(self._wa().get("hoch"))

    def an_ttTief(self): return bool(self._wa().get("tief"))

    def an_ttPunkte(self): return self._tt_liste_ist(True)

    def an_ttZahlen(self): return self._tt_liste_ist(False)

    def an_ttLinks(self): return self._wa().get("ausr", "links") == "links"

    def an_ttMitte(self): return self._wa().get("ausr") == "mitte"

    def an_ttRechts(self): return self._wa().get("ausr") == "rechts"

    def an_ttBlock(self): return self._wa().get("ausr") == "block"

    def an_ttVerteilt(self): return self._wa().get("ausr") == "verteilt"

    def an_ttFormatUebertragen(self): return getattr(self, "_tt_pinsel", None) is not None
