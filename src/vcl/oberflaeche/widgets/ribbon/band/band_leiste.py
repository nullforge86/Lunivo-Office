"""Das Band (Register): Reiter → Gruppen → Knöpfe, gebaut aus ressourcen/register.json.

register.json beschreibt Reiter, Gruppen und Knöpfe. Was `Befehle` nicht kennt, steht ausgegraut da.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

import json
import os

from system import pfade
from vcl.oberflaeche.widgets.bausteine.schrift import trennlinie

from PySide6.QtCore import QSize, QTimer, Qt, Signal
from PySide6.QtWidgets import QStackedWidget, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from writer.werkzeugleisten.reiter import lade_register

NICHT_DA = "{} — in der nativen Fassung noch nicht umgesetzt"
MIN_KNOPF = 36                                                  # kleinste Breite eines Bandknopfes in px


from vcl.oberflaeche.widgets.ribbon.band.band_stile import BandStileBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_reiter import BandReiterBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_raender import BandRaenderBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_zustand import BandZustandBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_schnellzugriff import BandSchnellzugriffBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_knoepfe import BandKnopfBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_gruppen import BandGruppenBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_uebersicht import BandUebersichtBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_start import BandStartBaustein
from vcl.oberflaeche.widgets.ribbon.band.band_bausteine import STANDARD_VERSTECKT, _FelderDict, _ReiterLeiste, _ReiterMitte


class RegisterBand(BandSchnellzugriffBaustein, BandReiterBaustein, BandUebersichtBaustein, BandStartBaustein, BandRaenderBaustein, BandZustandBaustein, BandStileBaustein, BandKnopfBaustein, BandGruppenBaustein, QWidget):
    """Kopfzeile (☰, Schnellzugriff, Reiter) und darunter das Band des gewählten Reiters."""

    seiteGebaut = Signal()

    # Maße des Bandes: normal und kompakt (Optionen ▸ Ansicht ▸ „Kompaktes Menüband“): niedrigeres Band, keine Gruppenunterschriften
    BAND_HOEHE = {False: 112, True: 88}
    GROSS_ICON = {False: 28, True: 24}

    def __init__(self, befehle, daten: dict | None = None, cfg: dict | None = None, schnell: list | None = None, kompakt: bool = True, *,
                 lage: str = "kopf", zentriert: bool = False):
        """Baut RegisterBand auf. ``lage``: Ort der Schnellzugriffsleiste (Kopf, unter dem Band, schwebend); ``zentriert``: Reiter in der Mitte
        des Kopfes."""
        super().__init__()
        self.setObjectName("bandKopf"); self.setAttribute(Qt.WA_StyledBackground, True)
        self.kompakt = kompakt
        self.cfg = cfg or {}
        self._schnell_wahl = schnell
        self.b = befehle
        self.daten = daten or lade_register()
        self.schalter: list[tuple[QToolButton, str]] = []     # (Knopf, Aktionsname) für Haken
        self.wechsler: list[tuple[QToolButton, str]] = []     # Knöpfe, deren Symbol dem zuletzt gewählten Menüeintrag folgt (Groß-/Kleinschreibung)
        self.knoepfe: list[tuple[QToolButton, str | None, bool]] = []   # (Knopf, Name, braucht Dokument)
        self.felder: dict[str, QWidget] = _FelderDict(self)
        self.fehlend: list[str] = []
        self._offen: dict[int, tuple] = {}                    # Stapelindex → (Seite, Reiter): noch nicht gebaute Reiter
        self._hat_dok = None
        self._ansichten: dict = {}                            # Stapelindex → Gruppenübersicht und Gruppendetail des Reiters
        self._objektart: str | None = None                    # Art des gewählten freien Objekts: zeigt Gruppen mit ``nur_bei`` (band_uebersicht)
        lay = _spalte("kein", self)
        self.kopf = _reihe("popup")
        self.menue_knopf = werkzeugknopf("band_menue_kopf", "Menü", symbol="menu", symbol_einpassen=True)
        self.menue_knopf.setObjectName("menueKnopf")
        self.kopf.addWidget(self.menue_knopf)
        self._schnellzugriff(lage)
        if self.schnell_lage == "kopf":
            self.kopf.addWidget(self.schnell_leiste)
        self._trenner()
        self.reiter = _ReiterLeiste()
        self.reiter.setObjectName("bandReiter")
        self.reiter.setDrawBase(False)
        self.reiter.setExpanding(False)
        self.reiter.setProperty("kompakt", kompakt)
        self.reiter_zentriert = zentriert
        if zentriert:                                             # Schnellzugriff ▸ Menübandreiter zentriert: Mitte des ganzen Kopfes
            self.kopf.addWidget(_ReiterMitte(self.reiter), 1)
        else:
            self.kopf.addWidget(self.reiter, 1)
        zeile = QWidget(); zeile.setObjectName("bandKopfZeile"); zeile.setAttribute(Qt.WA_StyledBackground, True)
        zeile.setLayout(self.kopf)
        lay.addWidget(zeile)
        self.stapel = QStackedWidget()
        self.stapel.setObjectName("bandStapel")
        self.stapel.setFixedHeight(self.BAND_HOEHE[kompakt])
        lay.addWidget(self.stapel)
        linie = self.linie = trennlinie(tief=True)
        linie.setObjectName("bandLinie")                          # das Thema nimmt ihr die harte Kante: die Bandkarte grenzt das Band ab
        lay.addWidget(linie)
        self._schnell_ablegen(lay)
        self.kontext_index: dict[str, int] = {}
        self.kontext_weitere: dict[str, list[int]] = {}               # weitere Reiter desselben Kontexts (Tabellenstil neben Tabellentools)
        for r in self._plan_angepasst():
            self._reiter(r)
        self.reiter.currentChanged.connect(self._reiter_gewaehlt)
        self.reiter.tabBarClicked.connect(self._reiter_geklickt)
        self.reiter.doppelt.connect(self.einklappen_umschalten)
        self.reiter.setCurrentIndex(self._start_index())          # Start
        QTimer.singleShot(0, self._im_leerlauf_bauen)

    @property
    def bandfehler(self) -> list[str]:
        """Fehlende Befehle aller Seiten."""
        self._alle_bauen()
        return sorted(set(self.fehlend))

    einklappbar = True          # Optionen ▸ Doppelklick blendet das Band aus
    _eingeklappt = False

    def _trenner(self):
        """Trennlinie im Kopf."""
        self.kopf.addWidget(trennlinie(senkrecht=True, tief=True))

    # ---- Reiter und Gruppen -------------------------------------------------------------------------------


    def gruppe_widget(self, g: dict) -> QWidget:
        """Eine Gruppe als eigenständiges Widget (für die Seitenleiste)."""
        return self._gruppe(g)
