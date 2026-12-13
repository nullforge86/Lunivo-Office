"""Texttools ▸ Schrift: Schriftart, Größe, Auszeichnungen, Unterstreichung, Hervorhebung und Schriftfarbe des markierten Textobjekts.

Die Klappen „Unterstrichen“, „Hervorhebung“ und „Schriftfarbe“ sind die des Reiters Start: sie wirken bei gewähltem Textobjekt auf dessen Text."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import Farbe, VORGABE_MARKER
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class TextToolsSchrift:
    """Befehle „Schrift“ des Reiters „Textwerkzeuge“."""
    def ttSchriftart(self, name):
        """Schriftart setzen."""
        self._wa_set(schrift=str(name))

    def ttGroesse(self, pt):
        """Schriftgröße setzen."""
        try:
            pt = float(str(pt).replace(",", "."))
        except ValueError:
            return
        if 1 <= pt <= 400:
            self._wa_set(pt=pt)

    def _tt_pt(self, delta):
        """Schriftgröße schrittweise ändern."""
        pt = float(self._wa().get("pt", 36 if self.tt_art() == "wordart" else 11))
        self._wa_set(pt=max(1.0, min(400.0, pt + delta)))

    def ttGroesser(self, k=None):
        """Bedienaktion »tt Groesser«."""
        self._tt_pt(2)

    def ttKleiner(self, k=None):
        """Bedienaktion »tt Kleiner«."""
        self._tt_pt(-2)

    def ttSchlicht(self, k=None):
        """Formatierung löschen: Schrift, Auszeichnungen, Hervorhebung, Effekte, Liste und Absatzwerte zurück auf die Vorgabe der Vorlage."""
        self._wa_set(schrift=None, pt=None, fett=None, kursiv=None, unter=None, durch=None, hoch=None, tief=None, hervor=None, effekt=None,
                     liste=None, einzug=None, richtung=None, zeilenabstand=None, ausr=None, fuell=None, kontur=None, kontur_breite=None)

    def _tt_umschalten(self, schl, standard=False):
        """Zeichenmerkmal umschalten."""
        self._wa_set(**{schl: not bool(self._wa().get(schl, standard))})

    def ttFett(self, k=None):
        """Bedienaktion »tt Fett«."""
        self._tt_umschalten("fett", self.tt_art() == "wordart")

    def ttKursiv(self, k=None):
        """Bedienaktion »tt Kursiv«."""
        self._tt_umschalten("kursiv")

    def ttUnter(self, k=None):
        """Bedienaktion »tt Unter«."""
        self._wa_set(unter=None if self._wa().get("unter") else "einfach")

    def ttDurch(self, k=None):
        """Bedienaktion »tt Durch«."""
        self._tt_umschalten("durch")

    def ttHoch(self, k=None):
        """Bedienaktion »tt Hoch«."""
        self._wa_set(hoch=not self._wa().get("hoch", False), tief=None)

    def ttTief(self, k=None):
        """Bedienaktion »tt Tief«."""
        self._wa_set(tief=not self._wa().get("tief", False), hoch=None)

    def menue_ttDurch(self):
        """Klappe „Durchstreichen“."""
        m = MenueListe()
        m.eintrag("Durchgestrichen", self.ttDurch)
        m.eintrag("Nicht durchgestrichen", lambda: self._wa_set(durch=None))
        return m

    def ttHervorJetzt(self, k=None):
        """Bedienaktion »tt Hervor Jetzt«."""
        self._wa_set(hervor=getattr(self, "_marker", VORGABE_MARKER))

    def ttSchriftfarbeJetzt(self, k=None):
        """Bedienaktion »tt Schriftfarbe Jetzt«."""
        self._wa_set(fuell=getattr(self, "_schriftfarbe", Farbe.ROT))
