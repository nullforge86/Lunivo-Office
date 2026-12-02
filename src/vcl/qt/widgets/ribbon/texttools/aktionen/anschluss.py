"""Anschluss der Texttools an das markierte freie Textobjekt (WordArt oder Textfeld): Art erkennen, Angaben lesen und ändern.

Gemeinsame Grundlage der übrigen Bausteine dieses Reiters; ``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from writer.anbindung import frei_objekt_text_daten as _frei_objekt_text_daten


class TextToolsAnschluss:
    def tt_art(self) -> str | None:
        """Welches freie Textobjekt ist markiert? ``wordart`` | ``textfeld`` | None."""
        from vcl.qt.rendering import formen as FO
        art = FO.art_gewaehlt(self.ed) if self.ed else None
        return art if art in _frei_objekt_text_daten.text_arten() else None

    def _wa(self) -> dict:
        from vcl.qt.rendering import formen as FO
        z = FO.frei_objekt_ziel(self.ed) if self.ed else None
        return z[1] if z and z[0] in _frei_objekt_text_daten.text_arten() else {}

    def _wa_set(self, **kw) -> bool:
        """Angaben des markierten WordArt/Textfelds ändern; ohne Auswahl ein Hinweis in der Statuszeile."""
        from vcl.qt.rendering import formen as FO
        art = self.tt_art()
        if not (art and FO.frei_objekt_aendern(self.ed, art, **kw)):
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt oder Textfeld markieren.")
            return False
        self.w.band.aktualisieren()
        return True
