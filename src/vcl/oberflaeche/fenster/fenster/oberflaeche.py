"""Oberfläche: Register oder Symbolleisten."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.band import RegisterBand
from vcl.oberflaeche.widgets.ribbon.leisten import Symbolleisten
from writer.werkzeugleisten.reiter import lade_register
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.dialoge.optionen_seiten import lade_json


class OberflaecheBaustein:
    """Oberfläche: Register oder Symbolleisten. Baustein von ``MainWindow`` (siehe ``vcl/oberflaeche/fenster/fenster/programmfenster.py``)."""


    # ---- Oberfläche: Register oder Symbolleisten, angepasst ----------------------------------------------------
    def _symbole_anwenden(self):
        """Vom Benutzer getauschte Symbole anwenden."""
        symbole.uebersteuern(lade_json(self.settings, "ui/symbol_tausch", {}))


    def _band_erzeugen(self):
        """Band nach der gewählten Oberfläche erzeugen."""
        daten = lade_register()
        if self.settings.get("ui/oberflaeche", "register") == "symbolleisten":
            sym = Symbolleisten(self.befehle)
            sym.daten = daten
            return sym
        band = RegisterBand(self.befehle, daten, lade_json(self.settings, "ui/register_plan", {}),
                            lade_json(self.settings, "ui/schnellzugriff", None),
                            self.settings.get_bool("ui/band_kompakt", True))
        band.seiteGebaut.connect(self._verbinde_felder)
        band.seiteGebaut.connect(self._sync_format)
        return band


    def oberflaeche_aendern(self, art: str, menueleiste: bool):
        """Oberflächenart und Menüleiste ändern."""
        self.settings.set("ui/oberflaeche", art)
        if menueleiste != self.menubar_wanted:
            self.toggle_menubar()
        self.neu_bauen_band()


    def neu_bauen_band(self):
        """Band neu aufbauen und den Zustand erhalten."""
        optionen_offen = self.backstage.isVisible() and self.backstage.stapel.currentWidget() is self.backstage.seiten.get("optionen")
        unter = self.backstage.optionen_seite() if optionen_offen else None
        self._band_neu_bauen()
        if optionen_offen:                                         # Der Umbau (Design, Symbolgröße …) wirft niemanden aus den Optionen
            if hasattr(self.band, "reiter"):
                self.backstage_oeffnen("optionen", unter)
            else:                                                  # Symbolleisten-Oberfläche: kein Register, also Fenster
                self.backstage.hide(); self.arbeit.show()
                self.show_options(unter)


    def _band_neu_bauen(self):
        """Altes Band durch ein neues ersetzen."""
        alt = self.band
        idx = self.band_lay.indexOf(alt)
        self.band = self._band_erzeugen()
        self.band.einklappbar = self.settings.get_bool("ui/band_doppelklick", True)
        self.band.menue_knopf.clicked.connect(self.show_main_menu)
        self.band_lay.insertWidget(idx, self.band)
        alt.setParent(None); alt.deleteLater()
        self._backstage_verbinden()
        self._felder_verbunden = set()
        self._verbinde_felder()
        self._bereiche_bauen()
        self._refresh_ui()
