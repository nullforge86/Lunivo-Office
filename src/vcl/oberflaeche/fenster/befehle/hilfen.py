"""Gemeinsame Kleinigkeiten der Befehls-Bausteine."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.auswahl import farb_symbol
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung import FreieBilderKnoepfeMixin as F

farbfeld = farb_symbol


class FreiMenue:
    """Die Menüs des Reiters Zeichentools: dieselben Baukasten-Menüs wie neben dem Bild, wirken aber auf den Editor, der bei der Wahl aktuell ist."""

    @staticmethod
    def formstile(cmd):
        """Menü der Formstile für freie Objekte: derselbe Inhalt wie neben der Form im Dokument (Stile einer Themenfarbe, darunter die Farbpunkte),
        im Band aber groß – ohne das kompakte Einheitsmaß des Dokuments."""
        return F.frei_formstile_menue(None, None, lambda: cmd.ed, True)

    @staticmethod
    def fuell(cmd):
        """Menü der Füllungen für freie Objekte."""
        return F.frei_fuell_menue(None, None, lambda: cmd.ed)

    @staticmethod
    def kontur(cmd):
        """Menü der Konturen für freie Objekte."""
        return F.frei_kontur_menue(None, None, lambda: cmd.ed)
