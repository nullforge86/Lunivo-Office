"""Felder im Reiter „Kopf- und Fußzeile“: die vier Haken (``haken_feld``), Kopfzeilenhöhe und Fußzeilenhöhe (``abstandsfeld``); Werte kommen
vom Framework."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.kopffuss.abstandsfeld import abstandsfeld
from vcl.oberflaeche.widgets.ribbon.kopffuss.haken_feld import haken_block


class KopfFussFelder:
    """Eingabefelder des Reiters „Kopf- und Fußzeile“."""
    def _kf_abstandsfeld(self, zone: str, name: str, symbol: str):
        """Feld für den Abstand der Kopf- oder Fußzeile."""
        def lesen():
            """Abstand lesen."""
            fw = self._fw()
            if fw is None:
                return None
            o = fw.optionen()
            return o.kopf_abstand_mm if zone == "kopf" else o.fuss_abstand_mm

        def schreiben(wert):
            """Abstand setzen."""
            fw = self._fw()
            if fw is not None:
                fw.abstand_setzen(zone, float(wert))
        return abstandsfeld(name, symbol, lesen, schreiben)

    def feld_kfHaken(self):
        """Häkchenblock der Optionen."""
        return haken_block(self._fw)

    def feld_kopfHoehe(self):
        """Feld für die Kopfzeilenhöhe."""
        return self._kf_abstandsfeld("kopf", "Kopfzeilenhöhe", "kopfz")

    def feld_fussHoehe(self):
        """Feld für die Fußzeilenhöhe."""
        return self._kf_abstandsfeld("fuss", "Fußzeilenhöhe", "fussz")
