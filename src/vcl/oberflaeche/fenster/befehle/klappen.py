"""Zeichenformat im Band „Start“: die Klappmenüs (Unterstreichung, Durchstreichung, Einstellungen, Texteffekte, Schreibweise, Farben)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe, VoreinstellungMenue
from vcl.oberflaeche.widgets.menues.objektmenues import linien_menue_zeile
from vcl.oberflaeche.rendering import wordart as texteffekt, wordart as textfx, wordart as textfx_vorgaben
from vcl.oberflaeche.rendering.wordart import unter_zeichnen
import vcl.oberflaeche.widgets.bausteine.farben as BF
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class TextZeichenKlappen:
    # Linien im Menü am Knopf „Unterstrichen“ — dieselben acht wie in der Vorlage, als Bild
    """Klappmenüs der Zeichenformatierung."""
    UNTER_MENUE = ("einfach", "doppelt", "dick", "gepunktet", "gestrichelt", "strichpunkt", "strichpunktpunkt", "wellig")

    def menue_unterstrichKlappe(self):
        """Wie in der Vorlage: die Linienarten als Bild, „Mehr Unterstreichungen …“ (Fenster Schriftart) und „Unterstreichungsfarbe“ mit der
        gemeinsamen Farbpalette."""
        m = MenueListe()
        for art in self.UNTER_MENUE:
            linien_menue_zeile(m, "", art, 1.0, lambda a=art: self.ed and self.ed._zf({"unterstrichen": True, "unter_art": None if a == "einfach" else a}),
                               maler=lambda p, x0, y, x1, farbe, a=art: unter_zeichnen(p, x0, y, x1, a, farbe))
        m.trenner()
        m.eintrag("Mehr Unterstreichungen …", self.schriftartMehr)                  # das Fenster „Schriftart“ mit allen Arten und der Farbe der Linie
        pal = FarbPalette(m, keine_text="Automatisch", weitere_text="Weitere Unterstreichungsfarben …", titel="Unterstreichungsfarbe", pipette=False)
        pal.setTitle("Unterstreichungsfarbe")
        pal.gewaehlt.connect(lambda c: self.ed and self._unterfarbe(c))
        m.addMenu(pal)
        return m

    def _unterfarbe(self, farbe) -> None:
        """Farbe der Unterstreichung; ist der Text noch nicht unterstrichen, wird er es einfach (wie in der Vorlage)."""
        aenderung = {} if self.an_unter() else {"unterstrichen": True}
        aenderung["unter_farbe"] = farbe.name() if farbe is not None and farbe.isValid() else None
        self.ed._zf(aenderung)

    def menue_durchKlappe(self):
        """Menü der Durchstreich-Arten."""
        m = MenueListe()
        for art, text, symbol in self._DURCH:
            m.eintrag(text, lambda a=art: self._durch_waehlen(a), symbol=symbole.symbolbild(symbol, 16))
        return m

    def _durch_waehlen(self, art: str) -> None:
        """Durchstreich-Art wählen und anwenden."""
        self._durch_art = art
        self.durchJetzt()
        self.w.band.aktualisieren()

    def menue_einstellungenKlappe(self):
        """Knopf „Einstellungen“ wie in der Vorlage: die Fenster des Reiters Start."""
        m = MenueListe()
        m.eintrag("Schriftart …", self.schriftartMehr, symbol=symbole.symbolbild("schriftFenster", 16), kuerzel="Strg+D")
        m.eintrag("Absatz …", self.einzugGenau, symbol=symbole.symbolbild("absatzFenster", 16))
        m.eintrag("Formatvorlagen und Formatierung …", self.formatvorlagenBereich, symbol=symbole.symbolbild("pinsel", 16))
        return m

    def menue_texteffekteKlappe(self):
        """Menü am Knopf „Texteffekte“ wie in der Vorlage: WordArt, Schatten, Spiegelung, Leuchteffekt (je mit Bildchen zum Anklicken), 3D-Drehung und
        Transformieren (nur für Formen und Textfelder, hier ausgegraut), „Weitere Texteffekte …“ öffnet die Seitenleiste."""
        m = MenueListe()

        def untermenue(titel: str, keine: tuple | None) -> VoreinstellungMenue:
            """Untermenü für eine Effektart anlegen."""
            u = VoreinstellungMenue(m, keine=keine); u.setTitle(titel); m.addMenu(u)
            return u
        wa = untermenue("WordArt", None)
        vor = textfx.wordart_vorgaben()
        wa.abschnitt("Formatvorlage", [(str(i), textfx_vorgaben.wordart_icon(w, (56, 44)), n) for i, (n, w) in enumerate(vor)], 6)
        wa.gewaehlt.connect(lambda k: self.ed and self.ed._zf(texteffekt.zu_zeichen({**texteffekt.EFFEKT, **vor[int(k)][1]})))
        sc = untermenue("Schatten", ("Kein Schatten", textfx_vorgaben.voreinstellung_icon({})))
        sv = textfx.schatten_vorgaben()
        for abschnitt in ("Außen", "Innen", "Perspektive"):
            sc.abschnitt(abschnitt, [(str(i), textfx_vorgaben.voreinstellung_icon({"schatten": s}), n) for i, (a, n, s) in enumerate(sv) if a == abschnitt], 3)
        sc.gewaehlt.connect(lambda k: self._effekt_setzen(schatten=sv[int(k)][2] if k else None))
        sp = untermenue("Spiegelung(&R)", ("Keine Spiegelung", textfx_vorgaben.voreinstellung_icon({})))
        rv = textfx.reflektion_vorgaben()
        sp.abschnitt("Spiegelungsvarianten", [(str(i), textfx_vorgaben.voreinstellung_icon({"reflektion": r}), n) for i, (n, r) in enumerate(rv)], 3)
        sp.gewaehlt.connect(lambda k: self._effekt_setzen(reflektion=rv[int(k)][1] if k else None))
        le = untermenue("Leuchteffekt(&G)", ("Kein Leuchteffekt", textfx_vorgaben.voreinstellung_icon({})))
        lv = textfx.leuchten_vorgaben()
        le.abschnitt("Leuchtvarianten", [(str(i), textfx_vorgaben.voreinstellung_icon({"leuchten": g}), n) for i, (n, g) in enumerate(lv)], 6)
        le.gewaehlt.connect(lambda k: self._effekt_setzen(leuchten=lv[int(k)][1] if k else None))
        for titel in ("3D-Drehung", "Transformieren"): # wie in der Vorlage: nur für Formen und Textfelder, sonst ausgegraut
            a = m.untermenue(titel, aktiv=False)
        m.addSeparator()
        m.eintrag("Weitere Texteffekte(&O) …", self.texteffekte)
        return m

    def _aa_waehlen(self, wahl: str) -> None:
        """Schreibweise wählen und das Band aktualisieren."""
        self._aa = wahl
        self.w.band.aktualisieren()
        self.schreibweise()

    def menue_schreibweiseKlappe(self):
        """Menü zur Groß- und Kleinschreibung."""
        m = MenueListe()
        for wahl, text, symbol, _b in self._AA:
            m.eintrag(text, lambda w=wahl: self._aa_waehlen(w), symbol=symbole.symbolbild(symbol, 16))
        return m

    def _farbmenue(self, setzen, ohne_text, vorschau=None, **opt):
        """Die gemeinsame Farbpalette; ``setzen`` bekommt eine QColor oder None („keine“)."""
        m = FarbPalette(self.w, keine_text=ohne_text, **opt)
        def gewaehlt(c):
            """Vorschau beenden und die gewählte Farbe anwenden."""
            self.w.vorschau.ende()                            # erst die Vorschau zurücknehmen; sonst nähme ihr Ende beim Schließen die gewählte Farbe mit
            if self.ed:
                setzen(c)
        m.gewaehlt.connect(gewaehlt)
        if vorschau is not None:                              # Live-Vorschau beim Überfahren der Farben
            m.ueberfahren.connect(lambda c: self.w.vorschau.zeigen(lambda e: vorschau(c)))
            m.verlassen.connect(self.w.vorschau.ende)
            m.aboutToHide.connect(self.w.vorschau.ende)
        return m

    def menue_schriftfarbeKlappe(self):
        """Menü der Schriftfarbe."""
        def setze(c):
            """Schriftfarbe merken und anwenden."""
            self._schriftfarbe = c.name() if c else Farbe.SCHWARZ
            self.ed.textfarbe_setzen(c)
        return self._farbmenue(setze, "Automatisch", lambda c: self.ed.textfarbe_setzen(c))

    def menue_hervorhebenKlappe(self):
        """Menü der Hervorhebungsfarbe."""
        def setze(c):
            """Hervorhebung merken und anwenden."""
            self._marker = c.name() if c else BF.VORGABE_MARKER
            self.ed.hervorhebung_setzen(c)
        return self._farbmenue(setze, "Keine Hervorhebung", lambda c: self.ed.hervorhebung_setzen(c))
