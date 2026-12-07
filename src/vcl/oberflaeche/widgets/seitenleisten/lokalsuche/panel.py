"""Die Suche „In Dateien“ (Reiter im linken Feld „Suchen und ersetzen“): Suchfeld mit Lupe, die Filter, darunter die Fundstellen oder die leere Ansicht."""
from __future__ import annotations

from PySide6.QtCore import QThreadPool, Qt
from PySide6.QtWidgets import QLabel, QListWidget, QListWidgetItem, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_HOCH, LEERZUSTAND_ICON
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.symbole import symbolbild
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe, spalte
from vcl.oberflaeche.widgets.dialoge.ki import HintergrundSender
from writer.funktionen.lokalsuche import suchaktionen, suchwerte as w

from .aktionen import fundstelle_oeffnen, starten
from .suchfilter import SuchFilterFeld


class DateiSuchSeite(QWidget):
    """Seite zur Suche in lokalen Dateien."""
    def __init__(self):
        """Baut DateiSuchSeite auf."""
        super().__init__()
        v = spalte("oben", self)
        zeile = reihe("eng")
        self.feld = zeilenfeld("gross", platzhalter=w.PLATZHALTER, name=w.FELD)
        zeile.addWidget(self.feld, 1)
        self.los = werkzeugknopf("symbol", symbol="lupe", tooltip=w.SUCHEN, name=w.SUCHEN, aktion=self._suchen)
        zeile.addWidget(self.los)
        v.addLayout(zeile)
        self.filter_felder = SuchFilterFeld()
        v.addWidget(self.filter_felder)
        self.stand = hinweis_label("")
        v.addWidget(self.stand)
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_HOCH)
        self.liste.setWordWrap(True); self.liste.setAccessibleName(w.FUNDSTELLEN)
        v.addWidget(self.liste, 1)
        self.leer = self._leere_ansicht()
        v.addWidget(self.leer, 1)
        self.pool = QThreadPool(self)
        self.sender_ = HintergrundSender()
        self.sender_.fertig.connect(self._fertig)
        self.feld.returnPressed.connect(self._suchen)
        self.liste.itemActivated.connect(lambda it: fundstelle_oeffnen(self.window(), it.data(Qt.UserRole)))
        self._zeigen("")

    def _leere_ansicht(self) -> QWidget:
        """Anzeige ohne Ergebnisse."""
        feld = QWidget(); v = spalte("inhalt", feld)
        v.addStretch(1)
        bild = QLabel(); bild.setAlignment(Qt.AlignCenter)
        bild.setPixmap(symbolbild("lupe", LEERZUSTAND_ICON).pixmap(LEERZUSTAND_ICON, LEERZUSTAND_ICON))
        v.addWidget(bild)
        for text in (w.LEERE_ANSICHT, w.LEERE_ANSICHT_ZUSATZ):
            satz = hinweis_label(text); satz.setAlignment(Qt.AlignCenter)
            v.addWidget(satz)
        v.addStretch(1)
        return feld

    def _zeigen(self, meldung: str) -> None:
        """Die Meldung setzen; die Liste steht nur da, wenn sie Fundstellen hat, sonst die leere Ansicht."""
        self.stand.setText(meldung)
        self.stand.setVisible(bool(meldung))
        self.liste.setVisible(self.liste.count() > 0)
        self.leer.setVisible(self.liste.count() == 0)

    def aktivieren(self) -> None:
        """Suchfeld fokussieren."""
        self.feld.setFocus()

    def _suchen(self) -> None:
        """Suche starten."""
        if not self.los.isEnabled():
            return
        self.liste.clear()
        grund = starten(self.window(), self.pool, self.sender_, self.feld.text(), self.filter_felder)
        self.los.setEnabled(bool(grund))
        self._zeigen(grund or w.LAEUFT)

    def _fertig(self, ergebnis: dict) -> None:
        """Ergebnis anzeigen."""
        self.los.setEnabled(True)
        if "fehler" in ergebnis:
            self._zeigen(w.FEHLER.format(ergebnis["fehler"]))
            return
        for t in ergebnis["treffer"]:
            it = QListWidgetItem(suchaktionen.zeile(t)); it.setData(Qt.UserRole, t.pfad); it.setToolTip(t.pfad)
            self.liste.addItem(it)
        self._zeigen("" if self.liste.count() else w.NICHTS)
