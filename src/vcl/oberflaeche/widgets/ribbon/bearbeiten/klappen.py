"""Klappen (Pfeilmenüs) im Bereich „Bearbeiten“: Einfügen, Suchen oder Ersetzen, Auswählen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class BearbeitenKlappen:
    """Aufklappmenüs des Reiters „Bearbeiten“."""
    def menue_einfuegenKlappe(self):
        """Wie in der Vorlage: mit Formatierung, passend zum Ziel formatiert, als unformatierter Text, „Inhalte einfügen …“ und
        „Standard zum Einfügen festlegen …“ (Optionen ▸ Schreiben ▸ Bearbeiten und Einfügen)."""
        m = MenueListe()
        m.eintrag("Formatierter Text", self.einfuegen, symbol=symbole.symbolbild("einfFormatiert", 16))
        m.eintrag("Passend formatiert einfügen", self.einfuegenOhne, symbol=symbole.symbolbild("einfPassend", 16))
        m.eintrag("Unformatierter Text", self.einfuegenUnformatiert, symbol=symbole.symbolbild("einfUnformatiert", 16), kuerzel="Strg+Alt+T")
        m.trenner()
        m.eintrag("Inhalte einfügen …", self.inhalteEinfuegen, symbol=symbole.symbolbild("einfInhalte", 16), kuerzel="Strg+Alt+V")
        m.eintrag("Standard zum Einfügen festlegen …", lambda: self.w.show_options("bearbeiten"), symbol=symbole.symbolbild("einfStandard", 16))
        return m

    def menue_suchenKlappe(self):
        """„Suchen oder ersetzen“: Suchen, Ersetzen, Gehe zu — alle im Feld der linken Seitenleiste."""
        m = MenueListe()
        m.eintrag("Suchen …", self.suchen, symbol=symbole.symbolbild("lupe", 16), kuerzel="Strg+F")
        m.eintrag("Ersetzen …", self.ersetzen, symbol=symbole.symbolbild("ersetzen", 16), kuerzel="Strg+H")
        m.eintrag("Gehe zu …", self.geheZu, symbol=symbole.symbolbild("gehezu", 16), kuerzel="Strg+G")
        return m

    def menue_auswaehlenKlappe(self):
        """„Auswählen“ wie in der Vorlage."""
        m = MenueListe()
        m.eintrag("Alles auswählen", self.allesMarkieren, symbol=symbole.symbolbild("allesmark", 16), kuerzel="Strg+A")
        m.eintrag("Objekte auswählen", self.objekteWaehlen, symbol=symbole.symbolbild("objekte", 16))
        m.eintrag("Tabelle mit gestricheltem Rahmen auswählen", self.tabelleOhneRahmen, symbol=symbole.symbolbild("tabelleWahl", 16))
        m.eintrag("Text mit ähnlicher Formatierung auswählen", self.aehnlicheFormatierung, symbol=symbole.symbolbild("aehnlich", 16))
        m.eintrag("Auswahlbereich …", self.auswahlbereich, symbol=symbole.symbolbild("auswahlbereich", 16))
        return m
