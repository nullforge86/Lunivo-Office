"""Seitenleiste, Teil Schreibhilfe: Vorschläge und Funde als Karten zeigen, Hinweise und der leere Zustand."""
from __future__ import annotations

from vcl.oberflaeche.widgets.seitenleisten.panel.schreib_panel import HinweisKarte
from vcl.oberflaeche.widgets.bausteine.abstaende import PADDING_HINWEIS
from vcl.oberflaeche.widgets.seitenleisten.panel.schreib_leerzustand import SchreibLeerzustand
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label


LEERZUSTAND_DEHNUNG = 100                                # der Leerzustand nimmt die freie Höhe des Ergebnisbereichs: sein Inhalt steht in der Mitte


class SchreibhilfeFunde:
    """Anzeige der Funde und Vorschläge."""
    def zeige_vorschlaege(self, lst: list) -> None:
        """Vorschläge anzeigen."""
        self._funde_zeigen()                                 # die Karten kommen als Funde (quelle „ki“) über fundeGeaendert
        if not lst:
            self._leer("Die KI findet nichts, was sich leichter sagen ließe.")

    def _funde_zeigen(self) -> None:
        """Ergebnisse (Hinweise, Vorschläge, Übersetzung) erscheinen auf dem Reiter Prüfen — die Seitenleiste wird dafür geöffnet und umgestellt."""
        if self.isHidden() and hasattr(self.fenster, "toggle_sidebar"):
            self.fenster.toggle_sidebar()
        self.zeige_reiter("Prüfen")

    def zeige_hinweis(self, titel: str, text: str, cent) -> None:
        """Hinweiskarte anzeigen."""
        self._karten_leeren()
        self.liste.insertWidget(0, HinweisKarte(titel, text, cent, self.fenster, self))
        self._funde_zeigen()

    def _karten_leeren(self) -> None:
        """Karten entfernen."""
        while self.liste.count() > 1:
            it = self.liste.takeAt(0)
            w_ = it.widget()
            if w_ is not None:
                w_.hide(); w_.setParent(None); w_.deleteLater()

    def _leerzustand(self, titel: str, hinweis: str) -> None:
        """Der Leerzustand des Ergebnisbereichs: Symbol, Meldung und kurzer Hinweis, mittig (``self.meldung`` ist die Beschriftung mit der Meldung)."""
        leer = SchreibLeerzustand(titel, hinweis)
        self.meldung = leer.titel
        self.liste.insertWidget(0, leer, LEERZUSTAND_DEHNUNG)

    def _leer(self, text: str) -> None:
        """Text ohne Funde anzeigen."""
        m = hinweis_label(text, zusatz="padding: " f"{PADDING_HINWEIS}" ";")
        self.liste.insertWidget(0, m)
