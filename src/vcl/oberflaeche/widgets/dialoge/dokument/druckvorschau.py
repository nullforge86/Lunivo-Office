"""Die Druckvorschau als ganzes Fenster: oben Drucken…, Blattwechsel, Ansicht (Eine/Zwei/Alle Seiten), Zoom, Einpassen, Vorschau schließen.

    d = DruckVorschau(parent, quelle)          # quelle: Zwischenseiten aus vcl/oberflaeche/drucken/drucken.py
    d.drucken.connect(...)                     # „Drucken…“ schließt die Vorschau und meldet sich
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf_baustein

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK as _A_BLOCK, ABSTAND_GROSS as _A_GROSS, ABSTAND_MITTEL as _A_MITTEL

from vcl.oberflaeche.widgets.bausteine.zustaende import anwenden, raender, reihe as _reihe, spalte as _spalte

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft, farbflaeche, rolle as _rolle

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QComboBox, QDialog, QFrame, QLabel, QPushButton, QScrollArea, QSpinBox, QWidget

from vcl.oberflaeche.widgets.bausteine.schrift import trennlinie
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_DRUCKVORSCHAU_SEITEN, ABSTAND_MITTEL, BREITE_DRUCKVORSCHAU_SYMBOLKNOPF, BREITE_DRUCKVORSCHAU_ZOOMKNOPF, BREITE_SCHIENE, GROESSE_FENSTER_DRUCKVORSCHAU, HOEHE_FELD, ICON_GROSS, RAND_DRUCKVORSCHAU_SEITEN, RAND_KEIN, RAND_ZEILE_KARTE
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
ANSICHTEN = [(_t("druckvorschau.eine_seite"), 1), (_t("druckvorschau.zwei_seiten"), 2), (_t("druckvorschau.alle_seiten"), 0)]


class DruckVorschau(QDialog):
    """Fenster mit der Druckvorschau."""
    drucken = Signal()

    def __init__(self, parent, quelle):
        """Baut DruckVorschau auf."""
        super().__init__(parent)
        self.setWindowTitle(_t("druckvorschau.lunivo_office"))
        self._q, self._zoom, self._n = quelle, 1.0, 1
        self._gesamt = max(1, quelle.anzahl())
        v = _spalte("kein", self)
        leiste = _reihe("karte")
        druck = knopf_baustein("standard", _t("druckvorschau.drucken"), objektname="optFertig")
        druck.clicked.connect(lambda: (self.accept(), self.drucken.emit()))
        leiste.addWidget(druck); leiste.addSpacing(_A_BLOCK)
        def knopf(sym, tip, f):
            """Symbolknopf der Werkzeugleiste."""
            k = knopf_baustein("standard", symbol=sym, symbolgroesse="gross", tooltip=tip, ohne_rand=True, rolle="symbol", aktion=f)
            leiste.addWidget(k); return k
        knopf("chevron-first", _t("druckvorschau.erste_seite"), lambda: self._gehe(1))
        knopf("chevron-left", _t("druckvorschau.vorige_seite"), lambda: self._gehe(self._n - self._schritt()))
        self.nr = QSpinBox(); self.nr.setRange(1, self._gesamt); self.nr.valueChanged.connect(self._gehe)
        leiste.addWidget(self.nr); leiste.addWidget(QLabel(f"/ {self._gesamt}"))
        knopf("chevron-right", _t("druckvorschau.naechste_seite"), lambda: self._gehe(self._n + self._schritt()))
        knopf("chevron-last", _t("druckvorschau.letzte_seite"), lambda: self._gehe(self._gesamt))
        leiste.addSpacing(_A_BLOCK)
        self.ansicht = Auswahlfeld()
        for t, w in ANSICHTEN:
            self.ansicht.addItem(t, w)
        self.ansicht.currentIndexChanged.connect(lambda _=0: self._aufbauen())
        leiste.addWidget(self.ansicht); leiste.addSpacing(_A_BLOCK)
        leiste.addWidget(self._zoomknopf("−", _t("druckvorschau.verkleinern"), 1 / 1.25))
        self.prozent = QLabel("100 %"); self.prozent.setMinimumWidth(BREITE_SCHIENE); self.prozent.setAlignment(Qt.AlignCenter)
        leiste.addWidget(self.prozent)
        leiste.addWidget(self._zoomknopf("+", _t("druckvorschau.vergroessern"), 1.25))
        ein = knopf_baustein("standard", _t("druckvorschau.einpassen"), aktion=self.einpassen); leiste.addWidget(ein)
        leiste.addStretch(1)
        zu = knopf_baustein("standard", _t("druckvorschau.vorschau_schliessen"), aktion=self.reject); leiste.addWidget(zu)
        v.addLayout(leiste)
        linie = trennlinie(tief=True); v.addWidget(linie)
        self.flaeche = QScrollArea(); self.flaeche.setWidgetResizable(True); self.flaeche.setFrameShape(QFrame.NoFrame)
        v.addWidget(self.flaeche, 1)
        self.finished.connect(lambda _=0: self._q.schliessen())
        self.resize(*GROESSE_FENSTER_DRUCKVORSCHAU)

    def _zoomknopf(self, text, tip, faktor):
        """Knopf zum Zoomen."""
        k = knopf_baustein("standard", text, ohne_rand=True, rolle="symbol", tooltip=tip, name=text)
        k.clicked.connect(lambda: self._zoom_setzen(self._zoom * faktor))
        return k

    def _schritt(self) -> int:
        """Seiten je Blätterschritt."""
        return max(1, int(self.ansicht.currentData() or 1))

    def showEvent(self, e):
        """Bereitet den Inhalt beim Anzeigen vor."""
        super().showEvent(e)
        if not getattr(self, "_erst", False):
            self._erst = True
            self.einpassen()

    def einpassen(self) -> None:
        """Zoom, bei dem die Seiten der Ansicht ganz ins Fenster passen (bei „Alle Seiten“ die Breite einer Seite)."""
        b, h = self._q.groesse_px(self._n)
        vp = self.flaeche.viewport().size()
        k = self._schritt() if self.ansicht.currentData() else 1
        self._zoom_setzen(max(0.1, min((vp.width() - 40) / (b * k + 16 * (k - 1)), (vp.height() - 60) / h if self.ansicht.currentData() else 9)))

    def _zoom_setzen(self, z: float) -> None:
        """Zoom der Vorschau setzen."""
        self._zoom = max(0.1, min(4.0, z))
        self.prozent.setText(f"{round(self._zoom * 100)} %")
        self._aufbauen()

    def _gehe(self, n: int) -> None:
        """Zur Seite wechseln."""
        n = max(1, min(self._gesamt, n))
        if n == self._n and self._seiten:
            return
        self._n = n
        self.nr.blockSignals(True); self.nr.setValue(n); self.nr.blockSignals(False)
        self._aufbauen()

    _seiten: list = []

    def _aufbauen(self) -> None:
        """Seitenansicht aufbauen."""
        modus = self.ansicht.currentData()
        zeigen = list(range(1, self._gesamt + 1)) if modus == 0 else list(range(self._n, min(self._gesamt, self._n + modus - 1) + 1))
        inhalt = QWidget(); h = _spalte("standard", inhalt) if modus == 0 else _reihe("standard", inhalt)
        anwenden(h, "vorschau_seiten"); h.setAlignment(Qt.AlignCenter)
        self._seiten = []
        for n in zeigen:
            l = QLabel(); l.setPixmap(QPixmap.fromImage(self._q.bild(n, self._zoom))); l.setObjectName("vorschauSeite")
            eigenschaft(l, gewaehlt=(n == self._n))
            h.addWidget(l, 0, Qt.AlignCenter); self._seiten.append(l)
        self.flaeche.setWidget(inhalt)
        if modus == 0 and self._n > 1:
            self.flaeche.ensureWidgetVisible(self._seiten[self._n - 1], 0, 0)
