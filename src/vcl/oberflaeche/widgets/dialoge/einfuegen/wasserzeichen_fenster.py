"""Fenster „Wasserzeichen“ nach der Vorlage: oben Bildwasserzeichen, darunter Textwasserzeichen, Transparenz, rechts die Vorschau
und „Übernehmen für“. Höchstens eine der beiden Arten ist angekreuzt; ohne Kreuz gibt es kein Wasserzeichen.

    d = WasserzeichenDialog(parent, page.watermark, page)
    if d.exec(): d.ergebnis(), d.bereich()      # Wasserzeichen-Wörterbuch (oder None), "dokument" | "abschnitt"

Das Fenster ändert das Dokument nicht. Aufbau des Wörterbuchs: ``core/layout/drucklayout/ausgabe/seite/wasserzeichen.py``.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf

import os

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QFont, QImage, QPen
from PySide6.QtWidgets import QCheckBox, QComboBox, QDialog, QFontComboBox, QLabel, QPushButton, QSlider, QSpinBox
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe, spalte

from vcl.oberflaeche.rendering.formen.bildbearbeitung import bild_aus_datei
import vcl.oberflaeche.rendering.textfelder as WZ
from vcl.oberflaeche.widgets.bausteine.symbole import BILD_FILTER
from writer.anbindung import standardmasse
from writer.werte import mm_zu_px as mm_to_px
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, UmbruchSchalter, abschnittstitel
from vcl.oberflaeche.widgets.bausteine.felder import MassSpin
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_REGLER_MIN, HOEHE_KNOPF
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.menues.dropdown import Schriftauswahl
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_ZEICHEN_MITTEL
from writer.funktionen.objekte import wasserzeichen_formate, wasserzeichen_groessen, wasserzeichen_horizontal, wasserzeichen_standard_farbe, wasserzeichen_vertikal, wasserzeichen_vorgaben, wasserzeichen_zooms
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen

AUTOMATISCH = "Automatisch"


def _titel(text: str, feld) -> QLabel:
    """Beschriftung mit zugehörigem Feld."""
    t = QLabel(text); t.setBuddy(feld)
    return t


def _feld(w, breite: int = 0):
    """Breite eines Eingabefelds setzen."""
    if not isinstance(w, QComboBox):                        # Dropdowns bekommen ihre Höhe vom Baustein (DROPDOWN_HOEHE)
        w.setMinimumHeight(HOEHE_KNOPF)
    if breite:
        w.setMinimumWidth(breite)
    return w



def _lage_vorbelegen(fmt, hz, hm, vt, vm, a: dict, winkel_vorgabe: int) -> None:
    """Drehung, waagerechte und senkrechte Lage (Auswahl und mm) eines Bildes oder Textes aus den gespeicherten Angaben."""
    fmt.setCurrentIndex(max(0, fmt.findData(int(a.get("winkel", winkel_vorgabe) or 0))))
    hz.setCurrentIndex(max(0, hz.findData(a.get("h", "mitte")))); hm.setValue(float(a.get("h_mm", 0)))
    vt.setCurrentIndex(max(0, vt.findData(a.get("v", "mitte")))); vm.setValue(float(a.get("v_mm", 0)))

class WasserzeichenDialog(PanelFaehig, QDialog):
    """Dialog für das Wasserzeichen."""
    BEREICHE = (("dokument", "Gesamtes Dokument"), ("abschnitt", "Aktueller Abschnitt"))

    def __init__(self, parent=None, aktuell: dict | None = None, page=None, ordner: str = ""):
        """Baut WasserzeichenDialog auf."""
        super().__init__(parent)
        a = dict(aktuell or {})
        self._page = page or standardmasse()
        self._ordner = ordner
        self._bild_text = a.get("bild") or ""
        self.entfernt = False
        self.setWindowTitle("Wasserzeichen")
        haupt = spalte("fenster", self)
        g = FormularGitter()                                           # passt sich der Breite an: in der Seitenleiste eine Spalte, nichts abgeschnitten
        g.breit(QLabel("Wasserzeichen einstellen"))
        # ---- Bildwasserzeichen ----
        self.mit_bild = UmbruchSchalter("&Bildwasserzeichen"); g.breit(self.mit_bild)
        self.bild_knopf = _feld(knopf("standard", "Bild a&uswählen")); self.bild_name = QLabel("(Keine Grafik)")
        self.bild_name.setWordWrap(True)
        bz = FlussLayout(6); bz.addWidget(self.bild_knopf); bz.addWidget(self.bild_name); g.breit(bz)
        self.zoom = _feld(Auswahlfeld()); self.zoom.addItem(AUTOMATISCH, 0)
        for n in wasserzeichen_zooms():
            self.zoom.addItem(f"{n} %", n)
        self.auswaschen = UmbruchSchalter("Aus&waschen")
        g.breit(self.auswaschen)
        self.bild_format, self.bild_h, self.bild_h_mm, self.bild_v, self.bild_v_mm = self._lage_felder(g, "", (_titel("&Zoom:", self.zoom), self.zoom))
        self._bild_teile = [self.bild_knopf, self.bild_name, self.zoom, self.auswaschen, self.bild_format, self.bild_h, self.bild_h_mm,
                            self.bild_v, self.bild_v_mm]
        # ---- Textwasserzeichen ----
        self.mit_text = UmbruchSchalter("Te&xtwasserzeichen"); g.breit(self.mit_text)
        self.inhalt = _feld(Auswahlfeld()); self.inhalt.setEditable(True); self.inhalt.addItems(list(wasserzeichen_vorgaben()))
        self.schrift = _feld(Schriftauswahl()); self.schrift.zeichen(DROPDOWN_ZEICHEN_MITTEL)
        self.groesse = _feld(Auswahlfeld()); self.groesse.setEditable(True); self.groesse.addItem(AUTOMATISCH)
        for n in wasserzeichen_groessen():
            self.groesse.addItem(str(n))
        self.farbe = _feld(FarbFeld(a.get("farbe") or wasserzeichen_standard_farbe(), "Farbe"))
        g.zeile(_titel("&Inhalt:", self.inhalt), self.inhalt)
        g.reihe((_titel("&Schriftart:", self.schrift), self.schrift), (_titel("&Größe:", self.groesse), self.groesse))
        self.text_format, self.text_h, self.text_h_mm, self.text_v, self.text_v_mm = self._lage_felder(g, "t", (_titel("&Farbe:", self.farbe), self.farbe))
        self._text_teile = [self.inhalt, self.schrift, self.groesse, self.farbe, self.text_format, self.text_h, self.text_h_mm,
                            self.text_v, self.text_v_mm]
        # ---- Transparenz ----
        self.transparenz = QSlider(Qt.Horizontal); self.transparenz.setRange(0, 100); self.transparenz.setMinimumWidth(BREITE_REGLER_MIN)
        self.transparenz_zahl = _feld(QSpinBox(), 80); self.transparenz_zahl.setRange(0, 100); self.transparenz_zahl.setSuffix(" %")
        tz = reihe("standard"); tz.addWidget(self.transparenz, 1); tz.addWidget(self.transparenz_zahl)
        g.zeile(_titel("&Transparenz:", self.transparenz), tz)
        for t, f in ((self.transparenz, self.transparenz_zahl), (self.transparenz_zahl, self.transparenz)):
            t.valueChanged.connect(f.setValue)
        # ---- Vorschau, Übernehmen für (in der Vorlage rechts, in der Seitenleiste darunter) ----
        g.breit(abschnittstitel("Vorschau"))
        self.vorschau = VorschauFlaeche(self._male, 280)
        g.breit(self.vorschau)
        self.bereich_wahl = _feld(Auswahlfeld())
        for k, t in self.BEREICHE:
            self.bereich_wahl.addItem(t, k)
        g.zeile(_titel("Ü&bernehmen für:", self.bereich_wahl), self.bereich_wahl)
        haupt.addLayout(g); haupt.addStretch(1)
        fussleiste(self, haupt)
        self._vorbelegen(a)
        # Verbindungen
        self.mit_bild.toggled.connect(lambda an: self._art(an, self.mit_text))
        self.mit_text.toggled.connect(lambda an: self._art(an, self.mit_bild))
        self.bild_knopf.clicked.connect(self._bild_waehlen)
        for w in (self.zoom, self.bild_format, self.bild_h, self.bild_v, self.groesse, self.text_format, self.text_h, self.text_v):
            w.currentIndexChanged.connect(self._zustand)
        for w in (self.bild_h_mm, self.bild_v_mm, self.text_h_mm, self.text_v_mm, self.transparenz):
            w.valueChanged.connect(self._zustand)
        self.auswaschen.toggled.connect(self._zustand)
        self.inhalt.currentTextChanged.connect(self._zustand); self.groesse.currentTextChanged.connect(self._zustand)
        self.schrift.currentFontChanged.connect(self._zustand); self.farbe.farbeGeaendert.connect(self._zustand)
        self._zustand()

    def _lage_felder(self, g: FormularGitter, kuerzel: str, partner: tuple):
        """Format, Horizontal und Vertikal (je Liste und Abstand vom Rand)."""
        fmt = _feld(Auswahlfeld())
        for w, t in wasserzeichen_formate():
            fmt.addItem(t, w)
        felder = [fmt]
        g.reihe((_titel("F&ormat:" if kuerzel else "Fo&rmat:", fmt), fmt), partner)
        for titel, werte in (("&Horizontal:" if not kuerzel else "Hori&zontal:", wasserzeichen_horizontal()),
                             ("Verti&kal:" if not kuerzel else "&Vertikal:", wasserzeichen_vertikal())):
            c = _feld(Auswahlfeld())
            for k, t in werte:
                c.addItem(t, k)
            m = _feld(MassSpin()); m.setRange(0, 300); m.setDecimals(1); m.setAccessibleName(titel.replace("&", "") + " Abstand")
            g.reihe((_titel(titel, c), c), ("Abstand:", m))
            felder += [c, m]
        return tuple(felder)

    def _vorbelegen(self, a: dict) -> None:
        """Felder mit vorhandenem Wasserzeichen füllen."""
        bild = bool(a.get("bild"))
        text = bool((a.get("text") or "").strip()) and not bild
        self.mit_bild.setChecked(bild); self.mit_text.setChecked(text)
        if bild:
            self.bild_name.setText(a.get("bild_name") or "(Bild)")
            self.zoom.setCurrentIndex(max(0, self.zoom.findData(int(a.get("zoom", 0) or 0))))
        self.auswaschen.setChecked(bool(a.get("auswaschen", True)))
        if text:
            self.inhalt.setCurrentText(a["text"])
        if a.get("schrift"):
            self.schrift.setCurrentFont(QFont(a["schrift"]))
        pt = int(a.get("groesse_pt", 0) or 0) if "transparenz" in a or not text else int(a.get("groesse_pt", 80) or 0)
        self.groesse.setCurrentText(str(pt) if pt else AUTOMATISCH)
        _lage_vorbelegen(self.bild_format, self.bild_h, self.bild_h_mm, self.bild_v, self.bild_v_mm, a, 0)
        _lage_vorbelegen(self.text_format, self.text_h, self.text_h_mm, self.text_v, self.text_v_mm, a, -45)
        self.transparenz.setValue(int(a.get("transparenz", 50)))
        self.bereich_wahl.setCurrentIndex(1 if a.get("abschnitt") else 0)

    def _art(self, an: bool, andere: QCheckBox) -> None:
        """Text- und Bildwasserzeichen gegeneinander ausschließen."""
        if an and andere.isChecked():
            andere.setChecked(False)
        self._zustand()

    def _bild_waehlen(self) -> None:
        """Bild wählen."""
        wahl = datei_waehlen(self, "Bild auswählen", self._ordner or os.path.expanduser("~"),
                             BILD_FILTER)
        if wahl:
            self.bild_laden(wahl[0])

    def bild_laden(self, pfad: str) -> bool:
        """Bild aus der Datei laden."""
        img = bild_aus_datei(pfad, still=True)
        if img.isNull():
            self.bild_name.setText("(Bild lässt sich nicht lesen)")
            return False
        if max(img.width(), img.height()) > 2000:                     # klein genug für die Einrichtung des Dokuments
            img = img.scaled(2000, 2000, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self._bild_text = WZ.bild_zu_text(img)
        self.bild_name.setText(os.path.basename(pfad))
        self._zustand()
        return True

    def _zustand(self, *_a) -> None:
        """Felder je nach Art freigeben."""
        for w in self._bild_teile:
            w.setEnabled(self.mit_bild.isChecked())
        self.bild_name.setEnabled(True)
        for w in self._text_teile:
            w.setEnabled(self.mit_text.isChecked())
        aktiv = self.mit_bild.isChecked() or self.mit_text.isChecked()
        self.transparenz.setEnabled(aktiv); self.transparenz_zahl.setEnabled(aktiv)
        for hz, hm, vt, vm, an in ((self.bild_h, self.bild_h_mm, self.bild_v, self.bild_v_mm, self.mit_bild.isChecked()),
                                   (self.text_h, self.text_h_mm, self.text_v, self.text_v_mm, self.mit_text.isChecked())):
            hm.setEnabled(an and hz.currentData() != "mitte"); vm.setEnabled(an and vt.currentData() != "mitte")
        self.vorschau.update()

    def _male(self, p, r) -> None:
        """Vorschau zeichnen."""
        pw, ph = mm_to_px(self._page.width_mm), mm_to_px(self._page.height_mm)
        f = min(r.width() / pw, r.height() / ph)
        blatt = QRectF(r.center().x() - pw * f / 2, r.center().y() - ph * f / 2, pw * f, ph * f)
        p.save()
        p.setPen(QColor(Farbe.GRAU_HELL))                                  # Eckmarken des Satzspiegels wie in der Vorlage
        ml, mr = mm_to_px(self._page.margin_left_mm) * f, mm_to_px(self._page.margin_right_mm) * f
        mt, mb = mm_to_px(self._page.margin_top_mm) * f, mm_to_px(self._page.margin_bottom_mm) * f
        l = 6
        for x, y, dx, dy in ((blatt.left() + ml, blatt.top() + mt, -1, -1), (blatt.right() - mr, blatt.top() + mt, 1, -1),
                             (blatt.left() + ml, blatt.bottom() - mb, -1, 1), (blatt.right() - mr, blatt.bottom() - mb, 1, 1)):
            p.setPen(QPen(QColor(Farbe.GRAU_HELL), 1))
            p.drawLine(x, y, x + dx * l, y); p.drawLine(x, y, x, y + dy * l)
        p.translate(blatt.topLeft()); p.scale(f, f)
        WZ.wasserzeichen_zeichnen(p, self.ergebnis(), QRectF(0, 0, pw, ph))
        p.restore()

    def ergebnis(self) -> dict | None:
        """Das eingestellte Wasserzeichen; None, wenn keine Art angekreuzt ist (oder kein Bild bzw. kein Text da ist)."""
        if self.entfernt:
            return None
        w = {"transparenz": self.transparenz.value()}
        if self.bereich_wahl.currentData() == "abschnitt":
            w["abschnitt"] = True
        if self.mit_bild.isChecked() and self._bild_text:
            w.update(bild=self._bild_text, bild_name=self.bild_name.text(), zoom=self.zoom.currentData(), auswaschen=self.auswaschen.isChecked(),
                     winkel=self.bild_format.currentData(), h=self.bild_h.currentData(), h_mm=self.bild_h_mm.value(),
                     v=self.bild_v.currentData(), v_mm=self.bild_v_mm.value())
            return w
        text = self.inhalt.currentText().strip()
        if self.mit_text.isChecked() and text:
            g = self.groesse.currentText().strip()
            w.update(text=text, schrift=self.schrift.currentFont().family(), groesse_pt=int(g) if g.isdigit() else 0, farbe=self.farbe.farbe,
                     winkel=self.text_format.currentData(), h=self.text_h.currentData(), h_mm=self.text_h_mm.value(),
                     v=self.text_v.currentData(), v_mm=self.text_v_mm.value())
            return w
        return None

    def bereich(self) -> str:
        """Gewählter Geltungsbereich."""
        return self.bereich_wahl.currentData()
