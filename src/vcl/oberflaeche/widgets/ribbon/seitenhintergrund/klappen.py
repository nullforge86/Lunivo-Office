"""Klappen (Pfeilmenüs) für den Seitenhintergrund: Seitenfarbe mit Palette und dem Untermenü Wasserzeichen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.symbole import symbolbild


class SeitenhintergrundKlappen:
    """Aufklappmenüs des Reiters „Seitenhintergrund“."""
    def menue_seitenfarbe(self):
        """Klappe „Seitenfarbe“."""
        m = self._farbmenue(lambda c: self._seite_aendern(color=c.name() if c else ""), "Keine Farbe")
        return m

    def menue_seitenfarbeKlappe(self):
        """Seitenfarbe wie in der Vorlage: Palette, darunter Hintergrundbild und anderer Hintergrund (in Lunivo noch grau) und das
        Untermenü Wasserzeichen (dieselbe Galerie wie Einfügen ▸ Wasserzeichen)."""
        m = self.menue_seitenfarbe()
        m.addSeparator()
        m.eintrag("Hintergrundbild …", aktiv=False)
        m.untermenue("Anderer Hintergrund", aktiv=False)
        m.addSeparator()
        w = self.menue_wasserzeichenKlappe(); w.setTitle("Wasserzeichen")
        w.setIcon(symbolbild("wasserzeichen", 18))
        m.addMenu(w)
        return m
