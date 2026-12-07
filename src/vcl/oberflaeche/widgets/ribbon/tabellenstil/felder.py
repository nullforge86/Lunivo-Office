"""Felder im Reiter „Tabellenstil“: Stilgalerie, Linienart, Linienstärke mit Linienfarbe."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.tabellenstil.galerie import TabellenStilGalerie
from vcl.oberflaeche.widgets.ribbon.tabellenstil.stift_felder import linienart_feld, staerke_feld


class TabellenStilFelder:
    """Eingabefelder des Reiters „Tabellenstil“."""
    def feld_tsGalerie(self):
        """Galerie der Tabellenstile."""
        return TabellenStilGalerie(self)

    def feld_tsLinienart(self):
        """Feld der Linienart."""
        return linienart_feld(self.ts_stift().art, lambda art: self.ts_stift_setzen(art=art))

    def feld_tsStaerke(self):
        """Feld der Linienstärke."""
        return staerke_feld(self.ts_stift().breite_pt, lambda b: self.ts_stift_setzen(breite_pt=b), self.menue_tsLinienfarbe(),
                            lambda: self.ts_stift().farbe)
