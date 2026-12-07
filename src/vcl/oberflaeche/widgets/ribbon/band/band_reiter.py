"""Reiter-, Seiten- und Kontextnavigation des Menübands."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QFrame, QWidget

from writer.hauptfenster import reiterplan as plan
from writer.werkzeugleisten.reiter import hat_uebersicht
from vcl.oberflaeche.widgets.bausteine.abstaende import RAND_BANDREITER
from vcl.oberflaeche.widgets.ribbon.band.band_bausteine import STANDARD_VERSTECKT, _BandSeite, _GruppenTrenner


class BandReiterBaustein:
    """Verwaltet Menüband-Reiter, Seitenaufbau und Kontextregister."""

    def _reiter_gewaehlt(self, i: int) -> None:
        """Gewählte Seite bauen und zeigen."""
        self._seite_bauen(i)
        self.gruppe_zeigen(i, None)                        # ein Reiter beginnt immer mit seiner Gruppenübersicht
        self.stapel.setCurrentIndex(i)

    def _seite_bauen(self, i: int) -> None:
        """Seite beim ersten Öffnen bauen."""
        eintrag = self._offen.pop(i, None)
        if eintrag is None:
            return
        scroll, r = eintrag
        seite = QWidget()
        mitte = _spalte("kein", seite)                     # der Inhalt jedes Reiters steht senkrecht in der Mitte: ein- und zweizeilige Reiter auf derselben Achse
        h = _reihe("leiste")
        mitte.addStretch(1)
        mitte.addLayout(h)
        mitte.addStretch(1)
        if r.get("arbeitsleiste"):                         # Start: eine kompakte Zeile, der Rest steht unter „Mehr“
            self._start_bauen(h, r)
        elif hat_uebersicht(r):                            # erst die Gruppen-Icons, nach dem Klick die Befehle der Gruppe
            self._uebersicht_bauen(i, scroll, h, r)
            h.addStretch(1)
        else:
            for n, g in enumerate(r["gruppen"]):
                if n:
                    h.addWidget(_GruppenTrenner())
                h.addWidget(self._gruppe(g))
            h.addStretch(1)
        scroll.setWidget(seite)
        self.aktualisieren(self._hat_dok)                  # Zustand (aktiv/Haken) auch für die neuen Knöpfe
        self.seiteGebaut.emit()                            # aufrufendes Fenster gleicht neu verfügbare Felder ab

    def _alle_bauen(self) -> None:
        """Alle noch offenen Seiten bauen."""
        for i in list(self._offen):
            self._seite_bauen(i)

    def _im_leerlauf_bauen(self) -> None:
        """Nach dem Anzeigen: je Durchlauf einen Reiter bauen, damit die Oberfläche dazwischen bedienbar bleibt."""
        try:
            if self._offen:
                self._seite_bauen(next(iter(self._offen)))
            if self._offen:
                QTimer.singleShot(0, self._im_leerlauf_bauen)
        except RuntimeError:                                    # Band wurde inzwischen abgebaut
            pass

    def _reiter_geklickt(self, _i):
        """Eingeklapptes Band aufklappen."""
        if self._eingeklappt:
            self._eingeklappt = False
            self.stapel.setVisible(True)

    def einklappen_umschalten(self):
        """Band ein- oder ausklappen."""
        if not self.einklappbar:
            return
        self._eingeklappt = not self._eingeklappt
        self.stapel.setVisible(not self._eingeklappt)

    def _plan_angepasst(self) -> list[dict]:
        """Reiter in der Reihenfolge der Struktur — ausgeblendete weglassen, eigene Reihenfolge beachten (Register anpassen)."""
        alle = plan(self.daten)
        haupt = [r for r in alle if not r.get("kontext")]
        kontext = [r for r in alle if r.get("kontext")]
        ordnung = self.cfg.get("reihenfolge") or []
        versteckt = set(self.cfg["versteckt"] if "versteckt" in self.cfg else STANDARD_VERSTECKT) - {"Datei"}
        haupt.sort(key=lambda r: ordnung.index(r["name"]) if r["name"] in ordnung else 999)
        return [r for r in haupt if r["name"] not in versteckt] + kontext

    def _reiter(self, r: dict):
        """Reiterseite anlegen."""
        scroll = _BandSeite()
        scroll.setObjectName("bandSeite")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        self.stapel.addWidget(scroll)
        i = self.reiter.addTab(r["name"])
        self._offen[i] = (scroll, r)                              # Inhalt wird beim ersten Wählen oder im Leerlauf gebaut
        if r.get("kontext"):
            if r["kontext"] in self.kontext_index:
                self.kontext_weitere.setdefault(r["kontext"], []).append(i)
            else:
                self.kontext_index[r["kontext"]] = i
            self.reiter.setTabVisible(i, False)
            self.reiter.setTabData(i, "kontext")

    def kontext(self, name: str, sichtbar: bool, aktivieren: bool = False) -> None:
        """Kontext-Register (Tabellentools, Bildtools …) ein- oder ausblenden; ``aktivieren``: gleich öffnen."""
        i = self.kontext_index.get(name)
        if i is None:
            return
        alle = (i, *self.kontext_weitere.get(name, ()))              # die weiteren Reiter des Kontexts folgen dem ersten
        if sichtbar and aktivieren:
            for j in alle:
                self.reiter.setTabVisible(j, True)
            self.reiter.setCurrentIndex(i)
            return
        if self.reiter.isTabVisible(i) == sichtbar:
            return
        war_aktiv = self.reiter.currentIndex() in alle                 # Qt springt beim Ausblenden selbst zu einem Nachbarn: vorher merken
        for j in alle:
            self.reiter.setTabVisible(j, sichtbar)
        if not sichtbar and war_aktiv:
            self.reiter.setCurrentIndex(self._start_index())

    def _start_index(self) -> int:
        """Index des Reiters „Start“."""
        for i in range(self.reiter.count()):
            if self.reiter.tabText(i) == "Start":
                return i
        return 0
