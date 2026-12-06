"""Klappen im Reiter „Tabellenstil“: Schattierung, Rahmen, Linienfarbe."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.auswahl import RahmenMenue


class TabellenStilKlappen:
    def menue_tabelleSchattierung(self):
        def setze(col):
            e, t = self._tab()
            if t:
                e.zellformat({"hintergrund": col.name() if col else None})
        return self._farbmenue(setze, "Keine Farbe", weitere_text="Weitere Füllfarben …")

    def menue_tsRahmen(self):
        m = RahmenMenue(self.w, innen=True, mehr=self.tabelleRahmenSchattierung)
        m.gewaehlt.connect(lambda _seiten, schluessel: self.ts_rahmen(schluessel))
        return m

    def menue_tsLinienfarbe(self):
        return self._farbmenue(lambda c: self.ts_stift_setzen(farbe=c.name() if c else ""), None, automatisch="Automatisch",
                               weitere_text="Weitere Linienfarben …")
