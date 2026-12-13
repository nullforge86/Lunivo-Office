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

    # Beschriftung der Klappe „Umbrüche“ unter Einfügen: Seite, Spalte, Textfluss, dann die vier Abschnittsumbrüche
    UMBRUECHE_EINFUEGEN = ("Seitenumbruch(&P)", "Spaltenumbr&uch", "Textflussumbruch(&W)", "Abschnittsumbruch von &nächster Seite",
                           "Fortlaufenden Abschni&ttsumbruch", "Abschnittsumbruch von &gerader Seite", "Abschnittsumbruch v&on ungerader Seite")

    def menue_umbruecheKlappe(self):
        """Umbrüche wie in der Vorlage des Reiters Einfügen."""
        return self.umbrueche_menue(self.UMBRUECHE_EINFUEGEN)

    def umbrueche_menue(self, texte: tuple[str, ...]) -> MenueListe:
        """Die Klappe „Umbrüche“ mit der Beschriftung ``texte`` (Seite, Spalte, Textfluss, die vier Abschnittsumbrüche); dieselben Befehle in jedem Reiter."""
        seite, spalte, textfluss, *abschnitte = texte
        m = MenueListe()
        m.eintrag(seite, self.seitenumbruch, symbol=self._sym("umbruch"), kuerzel="Strg+Enter")
        m.eintrag(spalte, self.spaltenumbruch, symbol=self._sym("spaltenumbruch"))
        m.eintrag(textfluss, self.textflussumbruch, symbol=self._sym("textflussumbruch"), kuerzel="Umschalt+Enter")
        m.trenner()
        for (art, sym), text in zip((("NextPage", "abschnitt"), ("Continuous", "abschnittlaufend"), ("EvenPage", "abschnittgerade"),
                                     ("OddPage", "abschnittungerade")), abschnitte):
            m.eintrag(text, lambda a=art: self.abschnittsumbruch(None, a), symbol=self._sym(sym))
        return m

    def menue_leereSeiteKlappe(self):
        """Klappe „Leere Seite“."""
        m = MenueListe()
        m.eintrag("&Vertikal", lambda: self.leereSeite(None, False), symbol=self._sym("leereseite"))
        m.eintrag("&Horizontal", lambda: self.leereSeite(None, True), symbol=self._sym("querformat"))
        return m
