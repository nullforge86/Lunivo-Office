"""Einfügen ▸ Textfeld: Klappe und die Varianten „Vertikal“ und „Mehrzeiliger Text“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import einfuegen_aus_frei_objekt as einfuegen
from writer.funktionen.objekte import textfeld_standard


class EinfuegenTextfelder:
    """Befehle „Textfelder“ des Reiters „Einfügen“."""
    def menue_textfeldKlappe(self):
        """Klappe „Textfeld“."""
        m = MenueListe()
        m.eintrag("Horizontal", self.textfeld, symbol=self._sym("textrahmen"))
        m.eintrag("Vertikal", self.textfeldVertikal, symbol=self._sym("textrichtung"))
        m.eintrag("Mehrzeiliger Text", self.textfeldMehrzeilig, symbol=self._sym("block"))
        return m

    def textfeldVertikal(self, k=None):
        """Textfeld mit senkrecht laufendem Text: dasselbe freie Objekt wie das waagerechte (Rahmen, Griffe, Schnellleiste), Richtung vertikal."""
        if self.ed:
            from dataclasses import asdict
            einfuegen(self.ed, "textfeld", {**asdict(textfeld_standard()), "richtung": "senkrecht_rl"}, 70, 180)

    def textfeldMehrzeilig(self, k=None):
        """Bedienaktion »textfeld Mehrzeilig«."""
        if self.ed:
            from dataclasses import asdict
            einfuegen(self.ed, "textfeld", {**asdict(textfeld_standard()), "text": "Text hier eingeben\n\n"}, 400, 110)
