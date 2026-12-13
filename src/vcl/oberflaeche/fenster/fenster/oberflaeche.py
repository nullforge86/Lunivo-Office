"""Oberfläche: Registerband, angepasst."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.band import RegisterBand
from writer.werkzeugleisten.reiter import lade_register
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.dialoge.optionen_seiten import lade_json


class OberflaecheBaustein:
    """Oberfläche: Registerband, angepasst. Baustein von ``MainWindow`` (siehe ``vcl/oberflaeche/fenster/fenster/programmfenster.py``)."""


    # ---- Oberfläche: Registerband, angepasst -------------------------------------------------------------------
    def _symbole_anwenden(self):
        """Vom Benutzer getauschte Symbole anwenden."""
        symbole.uebersteuern(lade_json(self.settings, "ui/symbol_tausch", {}))


    def _band_erzeugen(self):
        """Registerband erzeugen."""
        band = RegisterBand(self.befehle, lade_register(), lade_json(self.settings, "ui/register_plan", {}),
                            lade_json(self.settings, "ui/schnellzugriff", None),
                            self.settings.get_bool("ui/band_kompakt", True),
                            lage=str(self.settings.get("ui/schnellzugriff_lage", "kopf")),
                            zentriert=self.settings.get_bool("ui/reiter_zentriert", False))
        band.seiteGebaut.connect(self._verbinde_felder)
        band.seiteGebaut.connect(self._sync_format)
        return band


    def neu_bauen_band(self):
        """Band neu aufbauen und den Zustand erhalten."""
        optionen_offen = self.backstage.isVisible() and self.backstage.stapel.currentWidget() is self.backstage.seiten.get("optionen")
        unter = self.backstage.optionen_seite() if optionen_offen else None
        self._band_neu_bauen()
        if optionen_offen:                                         # Der Umbau (Design, Symbolgröße …) wirft niemanden aus den Optionen
            self.backstage_oeffnen("optionen", unter)


    def _band_neu_bauen(self):
        """Altes Band durch ein neues ersetzen. Bis das neue Band steht, zeichnet das Fenster nicht: der Kopf blitzt nicht leer auf."""
        alt = self.band
        idx = self.band_lay.indexOf(alt)
        gezeigt = alt.band_gezeigt()                               # „Menüband anzeigen“ übersteht den Umbau
        self.setUpdatesEnabled(False)
        try:
            self.band = self._band_erzeugen()
            self.band.band_zeigen(gezeigt)
            self.band.einklappbar = self.settings.get_bool("ui/band_doppelklick", True)
            self.band.menue_knopf.clicked.connect(self.show_main_menu)
            self.band_lay.insertWidget(idx, self.band)
            self.band.show()                                       # sofort, nicht erst im nächsten Durchlauf: keine Lücke an seinem Platz
            alt.setParent(None); alt.deleteLater()
            self._backstage_verbinden()
            self._felder_verbunden = set()
            self._verbinde_felder()
            self._bereiche_bauen()
            self._refresh_ui()
            self.band.schweben_in(self.arbeit)
            self.band_lay.activate()
        finally:
            self.setUpdatesEnabled(True)
