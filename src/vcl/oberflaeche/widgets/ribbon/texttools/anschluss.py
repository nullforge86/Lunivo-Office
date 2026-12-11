"""Anschluss der Texttools an das markierte freie Textobjekt (WordArt oder Textfeld) oder den Text einer Form: Art erkennen, Angaben lesen und ändern.

Gemeinsame Grundlage der übrigen Bausteine dieses Reiters; ``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from writer.anbindung import text_arten
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import art_gewaehlt, ziel


class TextToolsAnschluss:
    """Anbindung des Reiters „Textwerkzeuge“."""
    def tt_art(self) -> str | None:
        """Welches freie Textobjekt ist markiert? ``wordart`` | ``textfeld`` | None."""
        art = art_gewaehlt(self.ed) if self.ed else None
        return art if art in text_arten() else None

    def tt_ziel(self) -> str | None:
        """Wessen Text gestalten Stile, Textfüllung, Textkontur und Texteffekte? ``wordart`` | ``textfeld`` | ``form`` (ihr Text) | None."""
        art = art_gewaehlt(self.ed) if self.ed else None
        return art if art in text_arten() or art == "form" else None

    def _wa(self) -> dict:
        """Daten des gewählten Textobjekts; bei einer Form steht die Farbe ihres Textes unter ``fuell`` (ihre eigene Füllung gehört nicht zum Text).
        Wird darin geschrieben, gelten die Zeichenformate der Markierung (Zustand der Knöpfe)."""
        z = ziel(self.ed) if self.ed else None
        if not z or not (z[0] in text_arten() or z[0] == "form"):
            return {}
        d = {**z[1], "fuell": z[1].get("farbe")} if z[0] == "form" else z[1]
        auswahl = self.ed.objekttext_auswahl()
        return {**d, **auswahl} if auswahl else d

    def _wa_set(self, **kw) -> bool:
        """Angaben des markierten WordArt/Textfelds oder des Textes der markierten Form ändern (beim Schreiben darin: Zeichenformate nur der
        Markierung; die Textfüllung einer Form ist ihre ``farbe``); ohne Auswahl ein Hinweis in der Statuszeile."""
        if not (self.tt_ziel() and self.ed.objekttext_formatieren(**kw)):
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt, ein Textfeld oder eine Form markieren.")
            return False
        self.w.band.aktualisieren()
        return True
