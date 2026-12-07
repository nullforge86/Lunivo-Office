"""Klappen (Pfeilmenüs) der Knöpfe im Reiter „Kopf- und Fußzeile“: baut die Menüs aus den Datenbeschreibungen des Frameworks."""
from __future__ import annotations

from writer.anbindung import zone, bild_aus_kopffuss_menues
from vcl.oberflaeche.widgets.ribbon.kopffuss.linien_menue import linien_menue
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_BANDKNOPF_ICON_KLEIN
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class KopfFussKlappen:
    """Aufklappmenüs des Reiters „Kopf- und Fußzeile“."""
    def _kf_menue(self, eintraege: tuple) -> MenueListe:
        """Menü aus Einträgen bauen."""
        m = MenueListe()
        self._kf_fuellen(m, eintraege)
        return m

    def _kf_fuellen(self, m: MenueListe, eintraege: tuple) -> None:
        """Menü mit Einträgen füllen."""
        for e in eintraege:
            bild = symbole.symbolbild(e.symbol, GROESSE_BANDKNOPF_ICON_KLEIN[0]) if e.symbol else None
            if e.ist_trenner:
                m.trenner()
            elif e.unter:
                self._kf_fuellen(m.untermenue(e.text, bild, e.aktiv), e.unter)
            else:
                m.eintrag(e.text, lambda a=e.aktion: self._kf_aktion(a), symbol=bild, aktiv=e.aktiv)

    def menue_kopfzeileKlappe(self):
        """Klappe „Kopfzeile“."""
        return self._kf_menue(zone("kopf"))

    def menue_fusszeileKlappe(self):
        """Klappe „Fußzeile“."""
        return self._kf_menue(zone("fuss"))

    def menue_kfBildKlappe(self):
        """Klappe „Bild“."""
        return self._kf_menue(bild_aus_kopffuss_menues())

    def menue_kopfLinieKlappe(self):
        """Klappe der Trennlinie."""
        return linien_menue(self._fw, self.w)
