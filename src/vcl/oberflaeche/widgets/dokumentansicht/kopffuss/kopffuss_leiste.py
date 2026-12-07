"""Die Leiste neben dem Etikett des aktiven Bereichs (Kopf- oder Fußzeile auf dem Blatt).

Welche Knöpfe es gibt und wann sie erscheinen, steht in ``writer`` (``blattknoepfe.LEISTE``); ihre Klappen füllt ``klappen.py``, das Feld
„Seitenzahlenformat“ und „Seitenzahl einfügen“ ist ``seitenzahl_panel.py``. Die Leiste setzt nur zusammen."""
from __future__ import annotations

from PySide6.QtWidgets import QWidget

from writer.funktionen.kopffuss import blattknoepfe
from vcl.oberflaeche.widgets.bausteine.farben import papierleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe
import vcl.oberflaeche.widgets.dokumentansicht.kopffuss.klappen as klappen
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.blattknopf import blattknopf
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.seitenzahl_panel import SeitenzahlPanel
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class KopfFussLeiste(QWidget):
    """``bearbeiter``: der ``KopfFussBearbeiter``, den die Klappen aufrufen."""

    def __init__(self, eltern: QWidget, bearbeiter):
        """Baut KopfFussLeiste auf."""
        super().__init__(eltern)
        zeile = reihe("eng", self)
        self.knopf = {}
        self._mit_seitenzahl = {}
        for beschreibung in blattknoepfe.LEISTE:
            k = self.knopf[beschreibung.schluessel] = blattknopf(beschreibung)
            self._mit_seitenzahl[beschreibung.schluessel] = beschreibung.mit_seitenzahl
            zeile.addWidget(k)
            fuellen = klappen.FUELLER.get(beschreibung.schluessel)
            if fuellen is not None:
                m = MenueListe(eltern)
                k.setMenu(m)
                m.aboutToShow.connect(lambda m=m, fuellen=fuellen: fuellen(m, bearbeiter))
            else:                                                 # „Seitenzahlenformat“ und „Seitenzahl einfügen“: das Aufklappfeld
                k.setMenu(self._panel(eltern, bearbeiter))
        papierleiste(self)                                       # sitzt auf dem weißen Papier: unabhängig vom Thema
        self.zahl_zeigen(False)

    def _panel(self, eltern: QWidget, bearbeiter) -> SeitenzahlPanel:
        """Das Feld mit Format, Position und „Übernehmen für“; beim Öffnen zeigt es den Stand der Zeile."""
        panel = SeitenzahlPanel(eltern)

        def zeigen():
            """Panel mit den aktuellen Werten zeigen."""
            zeile = bearbeiter.hf()
            panel.ort_setzen(bearbeiter.zone)
            panel.stand_setzen(zeile.text, bearbeiter.seitenzahlenformat(), zeile.align)
        panel.aboutToShow.connect(zeigen)
        panel.uebernommen.connect(bearbeiter.seitenzahl_einfuegen)
        return panel

    def zahl_zeigen(self, mit: bool) -> None:
        """Die Knöpfe zeigen, die zur Zeile passen: mit oder ohne Seitenzahl."""
        for schluessel, k in self.knopf.items():
            k.setVisible(self._mit_seitenzahl[schluessel] == mit)
        self.adjustSize()
