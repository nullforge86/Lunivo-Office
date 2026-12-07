"""Texttools ▸ Schrift: Schriftart, Größe, Auszeichnungen, Unterstreichung, Hervorhebung und Schriftfarbe des markierten Textobjekts."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, VORGABE_MARKER
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.rendering.wordart import unter_zeichnen
from vcl.oberflaeche.widgets.menues.objektmenues import linien_menue_zeile
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.dialoge.formatierung import SchriftartDialog, TEXTFORMAT_ZEICHEN as ZEICHEN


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

    def menue_ttUnter(self):
        """Wie bei Start: die Linienarten als Bild, „Mehr Unterstreichungen …“ und die Unterstreichungsfarbe; wirkt auf das Objekt."""
        m = MenueListe()
        for art in self.UNTER_MENUE:
            linien_menue_zeile(m, "", art, 1.0, lambda a=art: self._wa_set(unter=a),
                               maler=lambda p, x0, y, x1, farbe, a=art: unter_zeichnen(p, x0, y, x1, a, farbe))
        m.trenner()
        m.eintrag("Mehr Unterstreichungen …", self._tt_unter_dialog)
        pal = FarbPalette(m, keine_text="Automatisch", weitere_text="Weitere Unterstreichungsfarben …", titel="Unterstreichungsfarbe", pipette=False)
        pal.setTitle("Unterstreichungsfarbe")
        pal.gewaehlt.connect(lambda c: self._wa_set(unter=self._wa().get("unter") or "einfach", unterfarbe=c.name() if c is not None else None))
        m.addMenu(pal)
        return m

    def _tt_unter_dialog(self) -> None:
        """Das Fenster „Schriftart“ mit der Unterstreichung des Objekts; übernommen werden Art und Farbe der Linie."""
        d0 = self._wa()
        u = d0.get("unter")
        w = dict(ZEICHEN, unter=u if isinstance(u, str) else ("einfach" if u else ""), unterfarbe=d0.get("unterfarbe") or "")
        d = SchriftartDialog(self.w, w)
        if ausfuehren(d):
            neu = d.werte()
            self._wa_set(unter=neu.get("unter") or None, unterfarbe=(neu.get("unterfarbe") or None) if neu.get("unter") else None)

    def menue_ttDurch(self):
        """Klappe „Durchstreichen“."""
        m = MenueListe()
        m.eintrag("Durchgestrichen", self.ttDurch)
        m.eintrag("Nicht durchgestrichen", lambda: self._wa_set(durch=None))
        return m

    def ttHervorJetzt(self, k=None):
        """Bedienaktion »tt Hervor Jetzt«."""
        self._wa_set(hervor=getattr(self, "_marker", VORGABE_MARKER))

    def menue_ttHervor(self):
        """Klappe „Hervorhebung“."""
        def setze(c):
            """Hervorhebung setzen."""
            if c is not None:
                self._marker = c.name()
            self._wa_set(hervor=c.name() if c is not None else None)
        m = FarbPalette(self.w, keine_text="Keine Hervorhebung", titel="Hervorhebung")
        m.gewaehlt.connect(setze)
        return m

    def ttSchriftfarbeJetzt(self, k=None):
        """Bedienaktion »tt Schriftfarbe Jetzt«."""
        self._wa_set(fuell=getattr(self, "_schriftfarbe", Farbe.ROT))

    def menue_ttSchriftfarbe(self):
        """Klappe „Schriftfarbe“."""
        def setze(c):
            """Schriftfarbe setzen."""
            if c is not None:
                self._schriftfarbe = c.name()
            self._wa_set(fuell=c.name() if c is not None else None)
        m = FarbPalette(self.w, keine_text="Automatisch", titel="Schriftfarbe")
        m.gewaehlt.connect(setze)
        return m
