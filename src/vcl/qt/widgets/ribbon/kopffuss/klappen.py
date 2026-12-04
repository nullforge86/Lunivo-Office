"""Klappen (Pfeilmenüs) der Knöpfe im Reiter „Kopf- und Fußzeile“: baut die Menüs aus den Datenbeschreibungen des Frameworks."""
from __future__ import annotations

from writer.anbindung import gruppe, zone, linie_aus_kopffuss_menues, einstellungen
from vcl.qt.widgets.menues.dropdown import MenueListe


class KopfFussKlappen:
    def _kf_menue(self, eintraege: tuple) -> MenueListe:
        m = MenueListe()
        for e in eintraege:
            if e.ist_trenner:
                m.trenner()
            else:
                m.eintrag(e.text, lambda a=e.aktion: self._kf_aktion(a), aktiv=e.aktiv)
        return m

    def menue_kfGruppeKlappe(self):
        fw = self._fw()
        return self._kf_menue(gruppe(fw.bearbeitung_aktiv() if fw is not None else False))

    def menue_kopfzeileKlappe(self): return self._kf_menue(zone("kopf"))

    def menue_fusszeileKlappe(self): return self._kf_menue(zone("fuss"))

    def menue_kopfLinieKlappe(self): return self._kf_menue(linie_aus_kopffuss_menues())

    def menue_kfEinstellungenKlappe(self): return self._kf_menue(einstellungen())
