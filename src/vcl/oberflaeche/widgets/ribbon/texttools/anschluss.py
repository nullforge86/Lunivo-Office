"""Anschluss der Texttools an das markierte freie Textobjekt (WordArt oder Textfeld): Art erkennen, Angaben lesen und ändern.

Gemeinsame Grundlage der übrigen Bausteine dieses Reiters; ``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from writer.anbindung import text_arten
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import art_gewaehlt, ziel, aendern_aus_frei_objekt


class TextToolsAnschluss:
    """Anbindung des Reiters „Textwerkzeuge“."""
    def tt_art(self) -> str | None:
        """Welches freie Textobjekt ist markiert? ``wordart`` | ``textfeld`` | None."""
        art = art_gewaehlt(self.ed) if self.ed else None
        return art if art in text_arten() else None

    def _wa(self) -> dict:
        """Daten des gewählten Textobjekts."""
        z = ziel(self.ed) if self.ed else None
        return z[1] if z and z[0] in text_arten() else {}

    def _wa_set(self, **kw) -> bool:
        """Angaben des markierten WordArt/Textfelds ändern; ohne Auswahl ein Hinweis in der Statuszeile."""
        art = self.tt_art()
        if not (art and aendern_aus_frei_objekt(self.ed, art, **kw)):
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt oder Textfeld markieren.")
            return False
        self.w.band.aktualisieren()
        return True
