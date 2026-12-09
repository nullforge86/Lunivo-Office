"""Startseite (Dashboard) — Anschluss: setzt die Teile zur Seite „start“ der Datei-Ansicht zusammen und füllt sie.

Der Aufbau ist die ``Arbeitsflaeche`` des Baukastens (Navigation | Inhalt | Inspektor); sie bestimmt Breiten, Flächen und ob der Inspektor
neben oder unter dem Inhalt steht."""
from __future__ import annotations

from PySide6.QtWidgets import QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK, ABSTAND_NORMAL
from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import Arbeitsflaeche, reihe as _reihe, seitenrahmen, spalte as _spalte

from .backstage_start_aktionen import StartAktionen
from .backstage_start_details import details_leiste
from .backstage_start_felder import suchfeld, werkzeuge_fuellen
from .backstage_start_kacheln import neu_kacheln
from .backstage_start_leiste import start_leiste
from .backstage_start_liste import dokumentliste
from .backstage_start_zustaende import StartZustaende


def _leeren(layout) -> None:
    """Alle Elemente eines Layouts entfernen."""
    while layout.count():
        element = layout.takeAt(0)
        if element.widget() is not None:
            element.widget().hide()
            element.widget().deleteLater()


def _marke(text: str, rollenname: str) -> QLabel:
    """Umbrechende Beschriftung mit ihrer Rolle fürs Aussehen."""
    marke = QLabel(text)
    rolle(marke, rollenname)
    marke.setWordWrap(True)
    return marke


class BackstageStartBaustein(StartAktionen, StartZustaende):
    """Die Seite „Startseite“ der Datei-Ansicht."""

    def _start(self) -> QWidget:
        """Aufbau: Navigation, Inhalt und der Inspektor für die Dokumentdetails (ohne Auswahl ausgeblendet)."""
        leiste, self._bereichsknoepfe = start_leiste(self)
        self._gewaehlter_pfad = None
        self._eintraege = {}
        self._start_flaeche = Arbeitsflaeche(leiste, self._start_inhalt())
        self._bereich_zeigen()
        return self._start_flaeche

    def _start_inhalt(self) -> QWidget:
        """Der Inhalt: Überschrift, Schnellaktionen, Suche, Werkzeuge und Liste."""
        sa, v = seitenrahmen("")
        self._start_mitte = sa
        self._titel = _marke("", "seitentitel")
        self._untertitel = _marke(_t("dashboard.untertitel"), "nebentext")
        self._kacheln_halter = neu_kacheln(self._neues_dokument)
        self._listentitel = _marke(_t("dashboard.navi.zuletzt"), "ueberschrift")
        self._suchfeld = suchfeld(self)
        self._werkzeuge = _reihe("standard")
        liste = QWidget()
        self._liste_spalte = _spalte("kein", liste)
        v.addWidget(self._titel)
        v.addWidget(self._untertitel)
        v.addSpacing(ABSTAND_NORMAL)
        v.addWidget(self._kacheln_halter)
        v.addSpacing(ABSTAND_BLOCK)
        v.addWidget(self._listentitel)
        v.addWidget(self._suchfeld)
        v.addLayout(self._werkzeuge)
        v.addSpacing(ABSTAND_NORMAL)
        v.addWidget(liste)
        v.addStretch(1)
        return sa

    def _start_zeigen(self) -> None:
        """Die Startseite bringt ihre eigene Navigation mit."""
        self._links.hide()

    def _bereich_zeigen(self) -> None:
        """Überschrift und Schnellaktionen passend zum Bereich, Liste neu."""
        start = self.start_bereich == "start"
        self._titel.setText(_t("dashboard.navi." + self.start_bereich))
        for teil in (self._untertitel, self._kacheln_halter, self._listentitel):
            teil.setVisible(start)
        for schluessel, k in self._bereichsknoepfe.items():
            k.setChecked(schluessel == self.start_bereich)
        self._liste_neu()

    def _liste_neu(self) -> None:
        """Werkzeuge (gewählter Filter, Sortierung, Ansicht) und Liste neu."""
        _leeren(self._werkzeuge)
        werkzeuge_fuellen(self, self._werkzeuge)
        self._liste_fuellen()

    def _liste_fuellen(self) -> None:
        """Die sichtbaren Dokumente; verschwindet das gewählte, schließt sich der Inspektor."""
        _leeren(self._liste_spalte)
        alle = self._alle_eintraege()
        sichtbar = self._sichtbare(alle)
        self._eintraege = {e.pfad: e for e in sichtbar}
        if self._gewaehlter_pfad not in self._eintraege:
            self._gewaehlter_pfad = None
        self._dokumentknoepfe = {}
        if sichtbar:
            self._liste_spalte.addWidget(dokumentliste(self, sichtbar))
        else:
            leer = "dashboard.favoriten.leer" if self.start_bereich == "favoriten" else "dashboard.suche.leer" if alle else "datei.zuletzt.leer"
            self._liste_spalte.addWidget(_marke(_t(leer), "nebentext"))
        self._details_fuellen()

    def _details_fuellen(self) -> None:
        """Inspektor zum gewählten Dokument zeigen; ohne Auswahl blendet die Arbeitsfläche ihn aus."""
        eintrag = self._eintraege.get(self._gewaehlter_pfad)
        self._start_flaeche.inspektor_setzen(details_leiste(self, eintrag) if eintrag is not None else None)
