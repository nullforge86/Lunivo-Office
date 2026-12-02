"""Gemeinsame Kleinigkeiten der Befehls-Bausteine."""
from __future__ import annotations

from vcl.qt.widgets.menues.dropdown.auswahl.farben import farb_symbol

farbfeld = farb_symbol


class FreiMenue:
    """Die Menüs des Reiters Zeichentools: dieselben Baukasten-Menüs wie neben dem Bild, wirken aber auf den Editor, der bei der Wahl aktuell ist."""

    @staticmethod
    def formstile(cmd):
        from vcl.qt.widgets.dokumentansicht.bearbeitung import FreieBilderKnoepfeMixin as F
        return F.frei_formstile_menue(None, None, lambda: cmd.ed)

    @staticmethod
    def fuell(cmd):
        from vcl.qt.widgets.dokumentansicht.bearbeitung import FreieBilderKnoepfeMixin as F
        return F.frei_fuell_menue(None, None, lambda: cmd.ed)

    @staticmethod
    def kontur(cmd):
        from vcl.qt.widgets.dokumentansicht.bearbeitung import FreieBilderKnoepfeMixin as F
        return F.frei_kontur_menue(None, None, lambda: cmd.ed)
