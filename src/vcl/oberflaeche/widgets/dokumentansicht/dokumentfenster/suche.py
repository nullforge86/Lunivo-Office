"""Navigationsleiste, Feld Suchen und Ersetzen: Aufbau, Unterfenster und die Weitergabe an das Suchfeld."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen
from vcl.oberflaeche.widgets.seitenleisten.panel import ausfuehren_im_stapel
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_feld import SuchenFeld
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import TITEL


class NavigationSuche:
    # ---- Suchen und ersetzen (Reiter Suchen, Ersetzen, Gehe zu — siehe suchen_feld.py) ----------------------------------------------------
    """Seite Suche der Seitenleiste."""
    def _bau_suche(self) -> PanelRahmen:
        """Seite aufbauen."""
        r = PanelRahmen(TITEL["suche"])
        self.suchen_feld = SuchenFeld(self.get_editor, self.unterfenster)
        self.suchen_feld.schliessen.connect(self.hide)
        r.inhalt.addWidget(self.suchen_feld, 1)
        # Kurznamen für Hauptfenster und Tests
        f = self.suchen_feld
        self.suchfeld, self.ersatzfeld, self.treffer, self.gross, self.ganz = f.suchfeld, f.ersatzfeld, f.treffer, f.gross, f.ganz
        return r

    def zusatz_ausfuehren(self, d) -> bool:
        """Ein Zusatzfenster (Stimme und Tempo …) in dieser Leiste zeigen: dieselbe Schnittstelle wie die rechte Seitenleiste."""
        return self.unterfenster(d)

    def unterfenster(self, d) -> bool:
        """Ein Unterfenster (Schriftart, Absatz … für „Format“) als Seite hier in der linken Leiste zeigen — die rechte Seitenleiste bleibt zu."""
        return ausfuehren_im_stapel(self.stapel, d, self.width() - 36, max(300, self.height() - 140))

    def suche_zeigen(self, text: str = "", reiter: str = "Suchen", element: str = "") -> None:
        """Das Feld öffnen, die Markierung (oder ``text``) einsetzen und in das Suchfeld springen; ``reiter``: Suchen, Ersetzen oder Gehe zu."""
        ed = self.get_editor()
        if not text and reiter != "Gehe zu" and ed is not None and ed.hat_auswahl():
            text = ed.auswahl_text().replace("\u2029", " ")
        if text:
            self.suchfeld.setText(text)
        self.show(); self.zeige_tab("suche")
        self.suchen_feld.zeige(reiter, element)

    def _zaehlen(self) -> None:
        """Treffer zählen."""
        self.suchen_feld.zaehlen()

    def _weiter(self, rueckwaerts: bool) -> None:
        """Weitersuchen."""
        self.suchen_feld.weitersuchen(rueckwaerts)

    def _ersetzen_eins(self) -> None:
        """Einen Treffer ersetzen."""
        self.suchen_feld.ersetzen_eins()

    def _ersetzen_alle(self) -> None:
        """Alle Treffer ersetzen."""
        self.suchen_feld.ersetzen_alle()
