"""Aktionen der Dokumentansichten: Layout (Blatt, Entwurf …), Gliederung, Lineale, versteckter Text, Marken, Navigation. Einstellungen und Editor-Befehle liegen im Farmwork."""
from __future__ import annotations

from framework.befehle import ansicht as ansicht_einstellungen


class LayoutAktionen:
    """Bedienaktionen für Layout, Lineale, Marken und Navigation."""
    def w_setzeLayout(self, k=None, art="blatt"):
        """Bedienaktion »w setze Layout«."""
        t = self.w.current_tab()
        if t:
            if art != "blatt" and t.editor.gliederung:
                self.gliederung()
            t.set_layout(art)
            self.w.band.aktualisieren(True)
            self.w.ansicht_anzeigen()

    def w_layoutJetzt(self, k=None):
        """Bedienaktion »w layout Jetzt«."""
        t = self.w.current_tab()
        return t.layout_art if t else "blatt"

    def gliederung(self, k=None):
        """Bedienaktion »gliederung«."""
        t = self.w.current_tab()
        if not t:
            return
        if t.layout_art != "blatt":
            t.set_layout("blatt")
        self._ansicht().gliederung_umschalten()
        self.w.ansicht_anzeigen()

    def an_gliederung(self):
        """Schaltzustand von »gliederung«: Wahr, wenn eingeschaltet."""
        fw = self._ansicht()
        return bool(fw is not None and fw.gliederung_an())

    def augenschutz(self, k=None):
        """Augenschutzmodus umschalten: das Blatt aller offenen Dokumente in sanftem Grün (nur Anzeige)."""
        ansicht_einstellungen.augenschutz_umschalten(self.w.settings)
        self.w.lesehilfe_anwenden()
        self.w.ansicht_anzeigen()

    def an_augenschutz(self):
        """Schaltzustand von »augenschutz«: Wahr, wenn eingeschaltet."""
        return ansicht_einstellungen.augenschutz_an(self.w.settings)

    def linealZeigen(self, k=None):
        """Bedienaktion »lineal Zeigen«."""
        ansicht_einstellungen.lineal_umschalten(self.w.settings)
        self.w.lineale_anwenden()

    def linealHochZeigen(self, k=None):
        """Bedienaktion »lineal Hoch Zeigen«."""
        ansicht_einstellungen.lineal_hoch_umschalten(self.w.settings)
        self.w.lineale_anwenden()

    def an_linealZeigen(self):
        """Schaltzustand von »lineal Zeigen«: Wahr, wenn eingeschaltet."""
        return ansicht_einstellungen.lineal_zeigen(self.w.settings)

    def an_linealHochZeigen(self):
        """Schaltzustand von »lineal Hoch Zeigen«: Wahr, wenn eingeschaltet."""
        return ansicht_einstellungen.lineal_hoch_zeigen(self.w.settings)

    def versteckteZeigen(self, k=None):
        """Bedienaktion »versteckte Zeigen«."""
        ansicht_einstellungen.verstecktes_umschalten(self.w.settings)
        self.w.versteckt_anwenden()

    def an_versteckteZeigen(self):
        """Schaltzustand von »versteckte Zeigen«: Wahr, wenn eingeschaltet."""
        return ansicht_einstellungen.verstecktes_zeigen(self.w.settings)

    def markenZeigen(self, k=None):
        """Bedienaktion »marken Zeigen«."""
        fw = self._ansicht()
        if fw is not None:
            self.w.textbegrenzungen_setzen(not fw.marken_an())

    def an_markenZeigen(self):
        """Schaltzustand von »marken Zeigen«: Wahr, wenn eingeschaltet."""
        fw = self._ansicht()
        return bool(fw is not None and fw.marken_an())

    def navigation(self, k=None):
        """Bedienaktion »navigation«."""
        self.w.toggle_navigation()

    def an_navigation(self):
        """Schaltzustand von »navigation«: Wahr, wenn eingeschaltet."""
        return self.w.navigation.isVisible()
