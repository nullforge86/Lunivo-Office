"""Das Druckfenster: oben die Reiter „Standard“, „Lunivo-Office“ und „Drucker“, darunter die Vorschau des Blattes (eine Spalte).

    d = DruckDialog(parent, seiten=5, papier_mm=(210, 297), quer=False, start={...}, vorschau=lambda nummern, ein: [QImage, ...])
    if d.exec(): d.ergebnis()

``DruckAnsicht`` ist derselbe Inhalt ohne Knopfzeile (so liegt er auch im Menü unter „Drucken“). Der Baustein druckt nichts selbst;
``ergebnis()`` liefert die Wahl als Wörterbuch, der Aufrufer druckt (siehe ``vcl/oberflaeche/drucken/drucken.py``).
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import rolle as _rolle

from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte

from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t

import math
from typing import Callable

from PySide6.QtCore import QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QPainter
from PySide6.QtWidgets import QCheckBox, QComboBox, QDialog, QLabel, QLineEdit, QPushButton, QRadioButton, QSpinBox, QTabWidget, QWidget

from vcl.oberflaeche.drucken import PAPIER, blatt_zeichnen, papier_name, seiten_nach_wahl
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel, beschriftung_teilen
from vcl.oberflaeche.widgets.bausteine.zustaende import ZweiSpalter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL, BREITE_AB_ZWEISPALTER, BREITE_KNOPF_KLEIN, GROESSE_FENSTER_DRUCKEN, HOEHE_KNOPF_GROSS, ICON_GROSS, RAND_DRUCK_FUSS, RAND_DRUCK_SEITE, RAND_DRUCK_SPALTEN, RAND_FENSTER_DRUCKEN, RAND_FUSS_BACKSTAGE, RAND_KEIN, RAND_OBEN_SEITE
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.farben import SCHATTEN_BLATT
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken_baustein
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.dialoge.dokument.druck_aufbau import formular, kachelwerte, mehr_klappe, teile

KEIN_DRUCKER = _t("druck.kein_drucker_eingerichtet")
KEIN_DRUCKER_HINWEIS = _t("druck.kein_drucker_eingerichtet_es_wird_das_fe")
KOMMENTARE = [(_t("druck.keine_nur_das_dokument"), "keine"), (_t("druck.als_sprechblasen_am_rand"), "blasen")]
BLATTSEITEN = [(_t("druck.alle_seiten"), "alle"), (_t("druck.nur_vorderseiten_ungerade"), "vorder"), (_t("druck.nur_rueckseiten_gerade"), "rueck")]
BEIDSEITIG = [(_t("druck.aus"), "aus"), (_t("druck.lange_kante"), "lang"), (_t("druck.kurze_kante"), "kurz")]
ZUSTAND = {0: _t("druck.bereit"), 1: _t("druck.druckt"), 2: _t("druck.fehler"), 3: _t("druck.angehalten")}


def _kopf(text: str) -> QLabel:
    """Abschnittsüberschrift."""
    return abschnittstitel(text)


def _drucker_liste() -> list:
    """Verfügbare Drucker."""
    try:
        from PySide6.QtPrintSupport import QPrinterInfo
        return list(QPrinterInfo.availablePrinters())
    except Exception:
        return []


def _combo(eintraege, aktuell) -> QComboBox:
    """Auswahlfeld mit Einträgen."""
    c = Auswahlfeld()
    for text, wert in eintraege:
        c.addItem(text, wert)
    i = c.findData(aktuell)
    c.setCurrentIndex(max(0, i))
    return c


class _Reiter(AngepassteReiter):
    """Reiter, deren Höhe mit der Breite mitgeht: schmal umbrechen die Beschriftungen, die Seite wird höher (sonst überlappen die Felder)."""

    gestapelt = True                                          # nur gestapelt (schmal) geht die Höhe mit der Breite mit; nebeneinander bestimmt das Fenster die Höhe

    def hasHeightForWidth(self) -> bool:
        """Die Höhe hängt von der Breite ab."""
        return self.gestapelt

    def heightForWidth(self, w: int) -> int:
        """Höhe, die bei dieser Breite benötigt wird."""
        kopf = self.tabBar().sizeHint().height() + 4
        hoehen = []
        for i in range(self.count()):
            lay = self.widget(i).layout()
            wunsch = self.widget(i).sizeHint().height()                    # natürliche Höhe: nie darunter, sonst überlappen die Zeilen
            hoehen.append(max(wunsch, lay.totalHeightForWidth(w)) if lay is not None and lay.hasHeightForWidth() else wunsch)
        return kopf + max(hoehen or [0])


class DruckAnsicht(QWidget):
    """Reiter oben, Vorschau darunter. ``geaendert`` kommt bei jeder Änderung der Wahl."""
    geaendert = Signal()
    eigenschaften = Signal(str)                                   # Name des Druckers → der Aufrufer öffnet dessen Einstellungen
    seite_einrichten = Signal()                                   # der Aufrufer öffnet „Seite einrichten“
    druckoptionen = Signal()                                      # der Aufrufer öffnet die Optionen zum Drucken
    fenster_als_unterseite = True                                 # Fenster aus der Druckansicht (Seite einrichten …) öffnen sich als Unterseite der Datei-Ansicht

    def __init__(self, seiten: int, papier_mm: tuple[float, float] = (210, 297), quer: bool = False, start: dict | None = None, *,
                 auswahl: bool = False, vorschau: Callable[[list[int], dict], list[QImage]] | None = None, parent=None):
        """Baut DruckAnsicht auf."""
        super().__init__(parent)
        s = start or {}
        self._seiten, self._vorschau, self._blatt = max(1, seiten), vorschau, 0
        self._cache: dict = {}
        self._sync = False
        self._drucker = _drucker_liste()
        hoch = (min(papier_mm), max(papier_mm))

        # ---- Reiter: breit (Datei-Ansicht) rechts neben dem Blatt wie in der Vorlage, schmal (Seitenleiste) oben ----------------
        self.reiter = _Reiter(); self.reiter.setDocumentMode(True)
        self.reiter.setUsesScrollButtons(False)                   # die flache Leiste (Basis) zeigt, was ganz passt; der Rest steht hinter „•••“

        # ---- Vorschau des Blattes in voller Höhe; die Blattnavigation steht rechts unter den Reitern -------------------------------
        unter = _spalte("fuss")
        self.flaeche = VorschauFlaeche(self._zeichnen, 300, flaeche=False)
        unter.addWidget(self.flaeche, 1)
        nav_zeile = FlussLayout()
        self.zeigen = haken_baustein("standard", _t("druck.vorschau"), an=bool(s.get("vorschau", True)))
        nav_zeile.addWidget(self.zeigen)
        self.nav = []
        for sym, tip, f in (("chevron-first", _t("druck.erstes_blatt"), lambda: self._gehe(0)),
                            ("chevron-left", _t("druck.voriges_blatt"), lambda: self._gehe(self._blatt - 1))):
            k = knopf("standard", symbol=sym, symbolgroesse="gross", tooltip=tip, aktion=f); self.nav.append(k); nav_zeile.addWidget(k)
        self.nr = QSpinBox(); self.nr.setMinimum(1); self.nr.valueChanged.connect(lambda n: self._gehe(n - 1))
        self.von = QLabel("/ 1")
        nav_zeile.addWidget(self.nr); nav_zeile.addWidget(self.von)
        for sym, tip, f in (("chevron-right", _t("druck.naechstes_blatt"), lambda: self._gehe(self._blatt + 1)),
                            ("chevron-last", _t("druck.letztes_blatt"), lambda: self._gehe(10 ** 6))):
            k = knopf("standard", symbol=sym, symbolgroesse="gross", tooltip=tip, aktion=f); self.nav.append(k); nav_zeile.addWidget(k)
        for k in self.nav:
            k.setFlat(True); _rolle(k, "symbol")
        self._blatt_box = QWidget(); self._blatt_box.setLayout(unter)
        self._steuer = _spalte("druckspalte"); self._steuer.addWidget(self.reiter, 1)    # Reiter mit den Kanten von Blattnavigation und Knopfzeile
        self._rechts = rechts = _spalte("kein"); rechts.addLayout(self._steuer, 1)
        self._gitter: list = []                                   # Raster aller Reiter: eine gemeinsame Beschriftungsspalte
        nav_fuss = _spalte("fuss"); nav_fuss.addLayout(nav_zeile); rechts.addLayout(nav_fuss)
        self._wahl_box = QWidget(); self._wahl_box.setLayout(rechts)
        self._fuss: QWidget | None = None
        # ---- beide in den ZweiSpalter: breit links das Blatt, rechts die Auswahl; schmal die Auswahl oben, das Blatt darunter -------
        self.spalten = ZweiSpalter(self._blatt_box, self._wahl_box, oben="rechts", gestapelt_stretch=(0, 1),
                                   raender_breit=RAND_DRUCK_SPALTEN, raender_gestapelt=RAND_OBEN_SEITE)
        self.spalten.angeordnet.connect(self._angeordnet)
        self._angeordnet(False)
        _h = _spalte("kein", self); _h.addWidget(self.spalten)
        self._standard(s, hoch, quer, auswahl)
        self._programm(s)
        self._druckerseite(s)
        beschriftung_teilen(*self._gitter)
        self.reiter.setCurrentIndex(max(0, min(2, int(s.get("reiter", 0)))))
        self._verdrahten()
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(250); self._timer.timeout.connect(self._neu_laden)
        self._aenderung()

    # ---- Anordnung nach Breite (macht der ZweiSpalter) -----------------------------------------------------------------------
    BREIT_AB = BREITE_AB_ZWEISPALTER                              # ab dieser Breite stehen Blatt und Auswahl nebeneinander (Datei-Ansicht)

    def _angeordnet(self, breit: bool) -> None:
        """Reiter je nach Breite stapeln."""
        self.reiter.gestapelt = not breit
        self.reiter.updateGeometry()

    def fuss_anfuegen(self, fuss) -> None:
        """Knopfzeile des Aufrufers (Hilfe, Drucken) rechts unter die Blattnavigation; das Blatt behält die volle Höhe."""
        self._fuss = QWidget(); self._fuss.setLayout(fuss)
        self._rechts.addWidget(self._fuss)

    def dokument_neu(self, seiten: int, papier_mm: tuple[float, float], quer: bool) -> None:
        """Das Dokument hat sich geändert (Seite eingerichtet): Blattzahl, Papier und Lage übernehmen, Vorschau neu erzeugen."""
        self._seiten = max(1, seiten)
        self._cache.clear()
        i = self.papier.findData(papier_name(min(papier_mm), max(papier_mm)))
        if i >= 0:
            self.papier.setCurrentIndex(i)
        self._lage_setzen(quer)

    # ---- Reiter „Standard“ ----------------------------------------------------------------------------------------------
    def _standard(self, s, hoch, quer, auswahl):
        """Reiter wie die Druckeinstellungen der Vorlage; Teile und Zeilen aus ``drucken.json`` (``druck_aufbau``)."""
        self._daten = lade("drucken")["standard"]
        self.name = Auswahlfeld()
        if self._drucker:
            for p in self._drucker:
                self.name.addItem(p.printerName(), p.printerName())
            i = self.name.findData(s.get("drucker", ""))
            self.name.setCurrentIndex(i if i >= 0 else max(0, next((j for j, p in enumerate(self._drucker) if p.isDefault()), 0)))
        else:
            self.name.addItem(KEIN_DRUCKER, "")
        self.kopien = QSpinBox(); self.kopien.setRange(1, 999); self.kopien.setValue(int(s.get("kopien", 1)))
        self.papier = self._papier_combo(s.get("papier") or papier_name(*hoch))
        self.text = zeilenfeld("frei", s.get("seiten_text", ""), platzhalter="1-3, 5")
        self.blattseiten = _combo(BLATTSEITEN, s.get("blattseiten", "alle"))
        aktionen = {"eigenschaften": lambda: self.eigenschaften.emit(self.name.currentData() or ""),
                    "hoch": lambda: self._lage_setzen(False), "quer": lambda: self._lage_setzen(True),
                    "seite_einrichten": self.seite_einrichten.emit, "druckoptionen": self.druckoptionen.emit,
                    "pro_blatt": self.pro_blatt_setzen, "mehr": self._mehr}
        t = teile(self._daten, aktionen)
        t.update(name=self.name, kopien=self.kopien, papier=self.papier, text=self.text, blattseiten=self.blattseiten)
        self.eig, self.hoch, self.quer = t["eigenschaften"], t["hoch"], t["quer"]
        self.reihenfolge, self.druckmodus, self.bereich = t["reihenfolge"], t["druckmodus"], t["bereich"]
        self._kacheln = {n: t[f"blatt_{n}"] for n in kachelwerte(self._daten)}
        self._mehr_knopf = t["blatt_mehr"]
        self.eig.setEnabled(bool(self._drucker))
        self.reihenfolge.setCurrentIndex(max(0, self.reihenfolge.findData(bool(s.get("sortieren", True)))))
        self.druckmodus.setCurrentIndex(max(0, self.druckmodus.findData(s.get("beidseitig", "aus"))))
        self.bereich.model().item(self.bereich.findData("auswahl")).setEnabled(auswahl)           # nicht Mögliches bleibt grau sichtbar
        self.bereich.setCurrentIndex(self.bereich.findData("seiten" if s.get("bereich") == "seiten" else "alle"))
        self._quer, self._pro_blatt = bool(s.get("quer", quer)), int(s.get("pro_blatt", 1))
        self._lage_zeigen(); self._pro_blatt_zeigen()
        w = QWidget(); f = _spalte("oben", w)
        self._gitter.append(formular(self._daten["aufbau"], t)); f.addLayout(self._gitter[-1])
        f.addStretch(1)
        self.reiter.addTab(w, _t("druck.standard"))

    def _lage_zeigen(self) -> None:
        """Hoch- und Querformat zeigen die Wahl."""
        self.hoch.setChecked(not self._quer); self.quer.setChecked(self._quer)

    def _lage_setzen(self, quer: bool) -> None:
        """Hoch- oder Querformat wählen; der Reiter „Drucker“ zieht mit."""
        self._quer = bool(quer)
        self._lage_zeigen()
        if not self._sync:
            self._sync = True
            self.lage2.setCurrentIndex(self.lage2.findData(self._quer))
            self._sync = False
        self._aenderung()

    def _pro_blatt_zeigen(self) -> None:
        """Die Kachel der gewählten Seitenzahl pro Blatt ist gedrückt; „Mehr“ für die übrigen."""
        for n, k in self._kacheln.items():
            k.setChecked(n == self._pro_blatt)
        self._mehr_knopf.setChecked(self._pro_blatt not in self._kacheln)

    def pro_blatt_setzen(self, n: int) -> None:
        """Seiten pro Blatt wählen."""
        self._pro_blatt = int(n)
        self._pro_blatt_zeigen()
        self._aenderung()

    def _mehr(self) -> None:
        """Klappe „Mehr“ öffnen; bis zur Wahl bleibt die bisherige Kachel gedrückt."""
        self._pro_blatt_zeigen()
        mehr_klappe(self._daten, self._mehr_knopf, self._pro_blatt, self.pro_blatt_setzen)

    @staticmethod
    def _papier_combo(aktuell: str) -> QComboBox:
        """Auswahlfeld der Papierformate."""
        c = Auswahlfeld()
        for n in PAPIER:
            c.addItem(n, n)
        if aktuell not in PAPIER:
            c.addItem(aktuell, aktuell)
        c.setCurrentIndex(c.findData(aktuell))
        return c

    # ---- Reiter „Lunivo-Office“ ------------------------------------------------------------------------------------------
    def _programm(self, s):
        """Reiter mit Optionen des Programms."""
        w = QWidget(); f = _spalte("oben", w)
        f.addWidget(_kopf(_t("druck.inhalt")))

        def haken(text, schl, vorgabe):
            """Kontrollkästchen mit gespeichertem Wert."""
            c = haken_baustein("standard", text, an=bool(s.get(schl, vorgabe))); f.addWidget(c); return c
        self.hintergrund = haken(_t("druck.seitenhintergrund"), "hintergrund", True)
        self.zeichnungen = haken(_t("druck.bilder_und_andere_grafikobjekte"), "zeichnungen", True)
        self.platzhalter = haken(_t("druck.textplatzhalter"), "platzhalter", False)
        self.steuer = haken(_t("druck.steuerelemente"), "steuerelemente", True)
        g = FormularGitter(); f.addLayout(g); self._gitter.append(g)
        self.kommentare = _combo(KOMMENTARE, s.get("kommentare", "keine")); g.zeile(_t("druck.kommentare"), self.kommentare)
        f.addWidget(_kopf(_t("druck.farbe")))
        self.schwarz = haken(_t("druck.text_schwarz_drucken"), "schwarz", False)
        f.addWidget(_kopf(_t("druck.seiten_2")))
        self.leere = haken(_t("druck.leere_seiten_mitdrucken"), "leere", True)
        f.addStretch(1)
        self.reiter.addTab(w, _t("druck.lunivo_writer"))

    # ---- Reiter „Drucker“ ------------------------------------------------------------------------------------------------
    def _druckerseite(self, s):
        """Reiter mit Druckeroptionen."""
        w = QWidget(); f = _spalte("oben", w)
        f.addWidget(_kopf(_t("druck.drucker")))
        g = FormularGitter(); f.addLayout(g); self._gitter.append(g)
        self.info = {}
        for i, k in enumerate((_t("druck.name"), _t("druck.status_2"), _t("druck.typ"), _t("druck.ort"), _t("druck.kommentar"))):
            self.info[k] = QLabel("—"); self.info[k].setWordWrap(True); g.zeile(k + ":", self.info[k])
        f.addWidget(_kopf(_t("druck.papier")))
        self.papier2 = self._papier_combo(self.papier.currentData())
        self.lage2 = _combo([(_t("druck.hochformat"), False), (_t("druck.querformat"), True)], self._quer)
        self.beidseitig = _combo(BEIDSEITIG, s.get("beidseitig", "aus"))
        g = FormularGitter(); f.addLayout(g); self._gitter.append(g)
        for text, c in ((_t("druck.papiergroesse"), self.papier2), (_t("druck.ausrichtung"), self.lage2), (_t("druck.beidseitig"), self.beidseitig)):
            g.zeile(text, c)
        f.addWidget(_kopf(_t("druck.geraet")))
        self.geraet = QLabel(); self.geraet.setWordWrap(True); f.addWidget(self.geraet)
        f.addStretch(1)
        self.reiter.addTab(w, _t("druck.drucker"))

    # ---- Verdrahtung ---------------------------------------------------------------------------------------------------
    def _verdrahten(self):
        """Doppelte Felder und Signale verbinden."""
        for a, b in ((self.papier, self.papier2), (self.druckmodus, self.beidseitig)):      # dieselbe Wahl auf beiden Reitern
            a.currentIndexChanged.connect(lambda _=0, a=a, b=b: self._gleich(a, b))
            b.currentIndexChanged.connect(lambda _=0, a=a, b=b: self._gleich(b, a))
        self.lage2.currentIndexChanged.connect(lambda _=0: self._lage_setzen(bool(self.lage2.currentData())))
        self.name.currentIndexChanged.connect(self._drucker_gewaehlt)
        self.text.textChanged.connect(lambda _t: (self.bereich.setCurrentIndex(self.bereich.findData("seiten")), self._aenderung()))
        for c in (self.bereich, self.reihenfolge, self.blattseiten, self.kommentare, self.beidseitig):
            c.currentIndexChanged.connect(lambda _=0: self._aenderung())
        for c in (self.hintergrund, self.zeichnungen, self.platzhalter, self.steuer, self.schwarz, self.leere, self.zeigen):
            c.toggled.connect(lambda _=False: self._aenderung())
        self.kopien.valueChanged.connect(lambda _=0: self._aenderung())
        self.reiter.currentChanged.connect(lambda _=0: self.geaendert.emit())
        self._drucker_gewaehlt()

    def _gleich(self, von: QComboBox, nach: QComboBox):
        """Wert eines Feldes auf sein Gegenstück übertragen."""
        if self._sync:
            return
        self._sync = True
        nach.setCurrentIndex(nach.findData(von.currentData()))
        self._sync = False
        self._aenderung()

    def _drucker_gewaehlt(self, *_):
        """Angaben zum gewählten Drucker anzeigen."""
        p = next((p for p in self._drucker if p.printerName() == self.name.currentData()), None)
        if p is None:
            for k in self.info:
                self.info[k].setText("—")
            self.info[_t("druck.status_2")].setText(KEIN_DRUCKER_HINWEIS)
            self.geraet.setText(_t("druck.erst_einen_drucker_waehlen"))
            return
        zustand = ZUSTAND.get(int(getattr(p.state(), "value", p.state())), _t("druck.bereit"))
        for k, t in ((_t("druck.name"), p.printerName()), (_t("druck.status_2"), zustand), (_t("druck.typ"), p.makeAndModel()), (_t("druck.ort"), p.location()), (_t("druck.kommentar"), p.description())):
            self.info[k].setText(t or "—")
        farbe = _t("druck.farbe") if getattr(p, "supportedColorModes", None) and len(p.supportedColorModes()) > 1 else _t("druck.schwarzweiss_oder_farbe")
        duplex = _t("druck.beidseitiger_druck_moeglich") if len(p.supportedDuplexModes()) > 1 else _t("druck.nur_einseitiger_druck")
        self.geraet.setText(f"{farbe} · {duplex}")
        for c in (self.beidseitig, self.druckmodus):
            c.setEnabled(len(p.supportedDuplexModes()) > 1)
        self._aenderung()

    def drucker_setzen(self, kopien: int, beidseitig: str) -> None:
        """Nach den Einstellungen des Systems: Kopien und Beidseitig übernehmen."""
        self.kopien.setValue(max(1, kopien))
        self.beidseitig.setCurrentIndex(max(0, self.beidseitig.findData(beidseitig)))

    # ---- Wahl lesen ------------------------------------------------------------------------------------------------------
    def ergebnis(self) -> dict:
        """Gewählte Druckeinstellungen."""
        b = PAPIER.get(self.papier.currentData())
        return {"drucker": self.name.currentData() or "", "bereich": self.bereich.currentData(),
                "seiten_text": self.text.text().strip(), "kopien": self.kopien.value(), "sortieren": bool(self.reihenfolge.currentData()),
                "blattseiten": self.blattseiten.currentData(), "papier": self.papier.currentData(), "papier_mm": b, "quer": self._quer,
                "pro_blatt": self._pro_blatt, "hintergrund": self.hintergrund.isChecked(), "zeichnungen": self.zeichnungen.isChecked(),
                "platzhalter": self.platzhalter.isChecked(), "steuerelemente": self.steuer.isChecked(), "kommentare": self.kommentare.currentData(),
                "schwarz": self.schwarz.isChecked(), "leere": self.leere.isChecked(), "beidseitig": self.beidseitig.currentData(),
                "vorschau": self.zeigen.isChecked(), "reiter": self.reiter.currentIndex()}

    def gueltig(self) -> bool:
        """Ein eigener Seitenbereich muss mindestens eine Seite treffen."""
        return bool(seiten_nach_wahl(self.ergebnis(), self._seiten))

    # ---- Vorschau --------------------------------------------------------------------------------------------------------
    def _blatt_mm(self) -> tuple[float, float]:
        """Blattmaße in mm mit Ausrichtung."""
        b, h = PAPIER.get(self.papier.currentData(), (210, 297))
        return (h, b) if self._quer else (b, h)

    def _blaetter(self) -> list[list[int]]:
        """Zu druckende Blätter."""
        e = self.ergebnis()
        nummern = seiten_nach_wahl(e, self._seiten)
        k = int(e["pro_blatt"])
        return [nummern[i:i + k] for i in range(0, len(nummern), k)] or [[]]

    def _aenderung(self):
        """Vorschau nach einer Änderung nachführen."""
        n = len(self._blaetter())
        self._blatt = min(self._blatt, n - 1)
        self.nr.blockSignals(True); self.nr.setMaximum(n); self.nr.setValue(self._blatt + 1); self.nr.blockSignals(False)
        self.von.setText(f"/ {n}")
        self.flaeche.setVisible(self.zeigen.isChecked())
        self.flaeche.update()
        self._timer.start()
        self.geaendert.emit()

    def _gehe(self, i: int):
        """Vorschaublatt wechseln."""
        self._blatt = max(0, min(i, len(self._blaetter()) - 1))
        self.nr.blockSignals(True); self.nr.setValue(self._blatt + 1); self.nr.blockSignals(False)
        self._neu_laden()

    def _neu_laden(self):
        """Vorschaubilder neu erzeugen."""
        if not (self._vorschau and self.zeigen.isChecked()):
            return
        nummern = self._blaetter()[self._blatt]
        e = self.ergebnis()
        schl = (tuple(nummern), e["hintergrund"], e["zeichnungen"], e["platzhalter"], e["steuerelemente"], e["schwarz"], e["leere"], e["kommentare"])
        if schl not in self._cache:
            self._cache[schl] = self._vorschau(nummern, e) if nummern else []
            if len(self._cache) > 24:
                self._cache.pop(next(iter(self._cache)))
        self._bilder = self._cache[schl]
        self.flaeche.update()

    def _zeichnen(self, p: QPainter, r) -> None:
        """Vorschaublatt zeichnen."""
        b, h = self._blatt_mm()
        f = min((r.width() - 10) / b, (r.height() - 10) / h)
        blatt = QRectF((r.width() - b * f) / 2, (r.height() - h * f) / 2, b * f, h * f)
        p.fillRect(blatt.translated(2, 3), QColor(*SCHATTEN_BLATT))
        p.fillRect(blatt, QColor(Farbe.PAPIER))
        bilder = getattr(self, "_bilder", [])
        if bilder and self.zeigen.isChecked():
            blatt_zeichnen(p, blatt, bilder, self._pro_blatt, rand=1.0 if self._pro_blatt > 1 else 0.0)


class DruckDialog(PanelFaehig, QDialog):
    """Das Druckfenster mit Knopfzeile: Hilfe links, „Abbrechen“ und „Drucken“ rechts."""

    def __init__(self, parent, seiten: int, papier_mm: tuple[float, float] = (210, 297), quer: bool = False, start: dict | None = None, *,
                 auswahl: bool = False, vorschau=None, hilfe: Callable | None = None):
        """Baut DruckDialog auf."""
        super().__init__(parent)
        self.setWindowTitle(_t("druck.drucken")); self.setModal(True); self.resize(*GROESSE_FENSTER_DRUCKEN)
        v = _spalte("aussen", self)
        self.ansicht = DruckAnsicht(seiten, papier_mm, quer, start, auswahl=auswahl, vorschau=vorschau)
        v.addWidget(self.ansicht, 1)
        h = knopf("standard", _t("druck.hilfe"))
        if hilfe:
            h.clicked.connect(hilfe)
        fuss = _spalte("fuss")
        self.ok = fussleiste(self, fuss, h, ok_text=_t("druck.drucken"))
        v.addLayout(fuss)
        self.ansicht.geaendert.connect(self._pruefen)
        self._pruefen()

    def _pruefen(self):
        """Drucken nur bei gültiger Eingabe erlauben."""
        self.ok.setEnabled(self.ansicht.gueltig())

    def ergebnis(self) -> dict:
        """Gewählte Druckeinstellungen."""
        return self.ansicht.ergebnis()
