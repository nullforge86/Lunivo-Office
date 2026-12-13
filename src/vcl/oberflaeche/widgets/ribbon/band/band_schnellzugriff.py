"""Schnellzugriffsleiste und schnelle KI-Aktionen des Menübands.

Befehle, Vorgabe und Pfeil stehen in ``ressourcen/daten/schnellzugriff.json``. Der Pfeil am Ende öffnet die Klappe ``schnellzugriff`` der Befehle
(Menüband anzeigen, Gruppennamen, Reiter zentriert, Position, Benutzerdefinierte Befehle). Die Leiste steht im Kopf neben „Menü“, als eigene Zeile
unter dem Band oder schwebt über der Arbeitsfläche (``schweben_in``)."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QToolButton, QWidget

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.drag_drop import schwebeleiste, schweben_lassen
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_GROSS, ICON_MITTEL
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe
from vcl.oberflaeche.widgets.ribbon.band.band_bausteine import _mit_kuerzel

_DATEN = lade("schnellzugriff")
LAGEN = ("kopf", "unten", "schwebend")                    # Schnellzugriff ▸ Position; die erste ist die Vorgabe


def _befehl(e: dict) -> tuple[str, str, str]:
    """Befehl der Leiste als (Symbol, Name, Aktion)."""
    return e["symbol"], _t(e["text"]), e["aktion"]


class BandSchnellzugriffBaustein:
    """Baut die Schnellzugriffsleiste, ihren Pfeil und ihre KI-Aktionsknöpfe und setzt sie an ihre Stelle."""

    SCHNELL = [_befehl(e) for e in _DATEN["befehle"] if e.get("vorgabe")]
    SCHNELL_ALLE = [_befehl(e) for e in _DATEN["befehle"]]
    _MIT_DOKUMENT = frozenset(e["aktion"] for e in _DATEN["befehle"] if e.get("dokument"))      # Knöpfe, die ein offenes Dokument brauchen

    schnell_unten: QWidget | None = None                   # Zeile unter dem Band (Lage „unten“)
    schnell_schwebe: QWidget | None = None                 # schwebende Leiste (Lage „schwebend“)

    def _tausch_rechtsklick(self, k: QToolButton, sym: str) -> None:
        """Rechtsklick auf einen Knopf: Fenster „Symbol austauschen“ mit der Zeichnung dieses Knopfes."""
        if not symbole.hat(sym):
            return
        k.setContextMenuPolicy(Qt.CustomContextMenu)
        k.customContextMenuRequested.connect(lambda _p, s=sym: self.b.symbolTauschen(None, s))

    def _schnellzugriff(self, lage: str):
        """Schnellzugriffsleiste bauen; ``lage``: Kopf, unter dem Band oder schwebend (unbekannt: Kopf)."""
        self.schnell_lage = lage if lage in LAGEN else LAGEN[0]
        self.schnell_leiste = QWidget()
        self.schnell = _reihe("kein", self.schnell_leiste)
        liste = self.SCHNELL if self._schnell_wahl is None else [e for e in self.SCHNELL_ALLE if e[2] in self._schnell_wahl]
        self.schnell_aktionen = [aktion for _s, _n, aktion in liste]
        for sym, name, aktion in liste:
            k = werkzeugknopf("standard", symbol=sym, symbolgroesse="mittel", symbol_einpassen=True,
                              tooltip=_mit_kuerzel(name), aktion=lambda a=aktion: self.b.tun(a))
            self._tausch_rechtsklick(k, sym)
            self.schnell.addWidget(k)
            self.knoepfe.append((k, aktion, aktion in self._MIT_DOKUMENT))
        self.schnell_pfeil = self._schnell_pfeil()

    def _schnell_pfeil(self) -> QToolButton | None:
        """Pfeil am Ende der Leiste mit der Klappe „Menüband / Schnellzugriff anpassen“."""
        menue = self._klappe("schnellzugriff")
        if menue is None:
            return None
        p = _DATEN["pfeil"]
        k = DropdownKnopf()
        k.setAutoRaise(True)
        k.setIcon(symbole.symbolbild(p["symbol"], ICON_MITTEL))
        k.setIconSize(QSize(ICON_MITTEL, ICON_MITTEL))
        k.setToolTip(_t(p["tip"]))
        k.setAccessibleName(_t(p["tip"]))
        k.menue_setzen(menue, geteilt=False, besitzen=True)
        self.schnell.addWidget(k)
        return k

    def _schnell_ablegen(self, lay) -> None:
        """Die Leiste unter das Band (``lay``: Spalte des Bandes) oder in eine schwebende Leiste legen; im Kopf steht sie schon."""
        if self.schnell_lage == "unten":
            zeile = QWidget()
            r = _reihe("leiste", zeile)
            r.addWidget(self.schnell_leiste)
            r.addStretch(1)
            lay.addWidget(zeile)
            self.schnell_unten = zeile
        elif self.schnell_lage == "schwebend":
            self.schnell_schwebe = schwebeleiste(self.schnell_leiste)
            self.destroyed.connect(self.schnell_schwebe.deleteLater)         # die Leiste liegt auf der Arbeitsfläche, nicht im Band

    def schweben_in(self, flaeche: QWidget) -> None:
        """Lage „schwebend“: die Leiste über ``flaeche`` legen (das Fenster ruft es, sobald die Arbeitsfläche steht)."""
        if self.schnell_schwebe is not None:
            schweben_lassen(self.schnell_schwebe, flaeche)

    def ki_schnell(self, aktionen: list, ausfuehren) -> None:
        """„Schnelle KI-Aktionen“ mit Zugriff „Schnellzugriff“: je ein Knopf hinter den übrigen der Schnellzugriffsleiste, vor dem Pfeil."""
        for k in getattr(self, "_ki_schnell_knoepfe", []):
            self.schnell.removeWidget(k); k.hide(); k.setParent(None); k.deleteLater()
        self._ki_schnell_knoepfe = []
        for a in aktionen:
            k = werkzeugknopf("standard", symbol="assistent", symbolgroesse="mittel", symbol_einpassen=True,
                              tooltip="KI: " + a.name, aktion=lambda a=a: ausfuehren(a))
            if self.schnell_pfeil is not None:
                self.schnell.insertWidget(self.schnell.indexOf(self.schnell_pfeil), k)
            else:
                self.schnell.addWidget(k)
            self._ki_schnell_knoepfe.append(k)
