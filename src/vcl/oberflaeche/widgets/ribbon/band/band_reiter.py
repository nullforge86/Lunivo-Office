"""Reiter-, Seiten- und Kontextnavigation des Menübands."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QEvent, QObject, QTimer, Qt
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QApplication, QFrame, QMenu, QWidget

from writer.hauptfenster import reiterplan as plan
from writer.werkzeugleisten.reiter import hat_uebersicht
from vcl.oberflaeche.widgets.bausteine.abstaende import RAND_BANDREITER
from vcl.oberflaeche.widgets.ribbon.band.band_bausteine import STANDARD_VERSTECKT, _BandSeite, _GruppenTrenner


class _Ausblender(QObject):
    """Ein ausgeblendetes Band, das ein Reiterklick vorübergehend zeigt, verschwindet wieder, sobald die Maus es verlässt oder der Fokus
    woandershin geht. Solange eine Klappe offen ist, bleibt es stehen; nach ihrem Schließen wird erneut geprüft. Beobachtet wird nur das Band
    selbst, nicht die ganze Anwendung."""

    def __init__(self, band: QWidget):
        """Beobachtet das Band, bis ``ende`` aufgerufen wird."""
        super().__init__(band)
        self._band = band
        band.installEventFilter(self)
        QApplication.instance().focusChanged.connect(self._fokus)

    def eventFilter(self, obj, ev) -> bool:
        """Die Maus verlässt das Band: im nächsten Durchlauf prüfen, ob es zu gehen hat."""
        if ev.type() == QEvent.Leave:
            QTimer.singleShot(0, self._pruefen)
        return False

    def _fokus(self, _alt, neu) -> None:
        """Der Fokus geht an etwas außerhalb des Bandes (z. B. Klick ins Dokument): prüfen."""
        if neu is not None and neu is not self._band and not self._band.isAncestorOf(neu):
            QTimer.singleShot(0, self._pruefen)

    def _pruefen(self) -> None:
        """Ausblenden, wenn keine Klappe offen ist und die Maus nicht über dem Band steht."""
        try:
            band = self._band
            klappe = QApplication.activePopupWidget()
            if isinstance(klappe, QMenu):                       # nach dem Schließen der Klappe noch einmal prüfen
                klappe.aboutToHide.connect(lambda: QTimer.singleShot(0, self._pruefen), Qt.SingleShotConnection)
            elif klappe is None and not band.rect().contains(band.mapFromGlobal(QCursor.pos())):
                band.vorlaeufig_ende()
        except RuntimeError:                                    # Band wurde inzwischen abgebaut
            pass

    def ende(self) -> None:
        """Nicht mehr beobachten."""
        self._band.removeEventFilter(self)
        QApplication.instance().focusChanged.disconnect(self._fokus)
        self.deleteLater()


class BandReiterBaustein:
    """Verwaltet Menüband-Reiter, Seitenaufbau und Kontextregister."""

    _ausblender: _Ausblender | None = None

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
            self._start_bauen(h, r)                        # immer, auch mit Gruppennamen: Start zeigt nie seine Gruppen (Entscheidung des Eigentümers)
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
        """Ausgeblendetes Band vorübergehend zeigen: es bleibt ausgeblendet und verschwindet wieder, sobald man es verlässt."""
        if self._eingeklappt and self._ausblender is None:
            self.stapel.setVisible(True)
            self._ausblender = _Ausblender(self)

    def vorlaeufig_ende(self) -> None:
        """Das vorübergehend gezeigte Band wieder ausblenden."""
        if self._ausblender is not None:
            self._ausblender.ende()
            self._ausblender = None
        if self._eingeklappt:
            self.stapel.setVisible(False)

    def einklappen_umschalten(self):
        """Band ein- oder ausklappen."""
        if not self.einklappbar:
            return
        self.band_zeigen(self._eingeklappt)

    def band_zeigen(self, an: bool) -> None:
        """Band unter den Reitern zeigen oder ausblenden (auch Schnellzugriff ▸ Menüband anzeigen, unabhängig vom Doppelklick)."""
        self._eingeklappt = not an
        self.vorlaeufig_ende()
        self.stapel.setVisible(an)

    def band_gezeigt(self) -> bool:
        """Wahr, wenn das Band unter den Reitern zu sehen ist (nicht eingeklappt)."""
        return not self._eingeklappt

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
