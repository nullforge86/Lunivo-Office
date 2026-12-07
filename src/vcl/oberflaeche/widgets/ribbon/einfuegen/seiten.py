"""Einfügen ▸ Seiten: Seitenumbruch, leere Seite, Kopf- und Fußzeile zeigen und die Klappen „Umbrüche“ und „Leere Seite“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class EinfuegenSeiten:
    """Befehle „Seiten“ des Reiters „Einfügen“."""
    def seitenumbruch(self, k=None):
        """Bedienaktion »seitenumbruch«."""
        if self.ed: self.ed.seitenumbruch_einfuegen()

    def leereSeite(self, k=None, quer=None):
        """Leere Seite: ein neues Blatt hinter der Seite der Schreibmarke (Vertikal/Horizontal; ohne Angabe wie die Seite davor).
        Der Text wird nicht geteilt; ein Blatt in anderer Ausrichtung steht in einem eigenen Abschnitt."""
        if self.ed:
            self.ed.leere_seite(quer)
            self.ed.marke_zeigen()

    def kopfFussZeigen(self, k=None):
        """Bedienaktion »kopf Fuss Zeigen«."""
        self.w.edit_header_footer(True)

    def menue_umbruecheKlappe(self):
        """Umbrüche wie in der Vorlage: Seite, Spalte, Textfluss, dann die vier Abschnittsumbrüche."""
        m = MenueListe()
        m.eintrag("Seitenumbruch(&P)", self.seitenumbruch, symbol=self._sym("umbruch"), kuerzel="Strg+Enter")
        m.eintrag("Spaltenumbr&uch", self.spaltenumbruch, symbol=self._sym("spaltenumbruch"))
        m.eintrag("Textflussumbruch(&W)", self.textflussumbruch, symbol=self._sym("textflussumbruch"), kuerzel="Umschalt+Enter")
        m.trenner()
        for art, text, sym in (("NextPage", "Abschnittsumbruch von &nächster Seite", "abschnitt"),
                               ("Continuous", "Fortlaufenden Abschni&ttsumbruch", "abschnittlaufend"),
                               ("EvenPage", "Abschnittsumbruch von &gerader Seite", "abschnittgerade"),
                               ("OddPage", "Abschnittsumbruch v&on ungerader Seite", "abschnittungerade")):
            m.eintrag(text, lambda a=art: self.abschnittsumbruch(None, a), symbol=self._sym(sym))
        return m

    def menue_leereSeiteKlappe(self):
        """Klappe „Leere Seite“."""
        m = MenueListe()
        m.eintrag("&Vertikal", lambda: self.leereSeite(None, False), symbol=self._sym("leereseite"))
        m.eintrag("&Horizontal", lambda: self.leereSeite(None, True), symbol=self._sym("querformat"))
        return m
