"""Das Fenster „Schriftart“ (Karteireiter Schriftart und Zeichenabstand) als Baustein.

    d = SchriftartDialog(parent, werte)             # werte: dict wie ``text_format.ZEICHEN``
    if d.exec(): d.werte()                           # dasselbe dict; ``zu_zeichen(werte)`` macht eine Änderung des Zeichenformats daraus

Aufbau wie in der Vorlage: Schriftart, Schriftschnitt und Größe für asiatischen Text, für westlichen Text und für komplexe Schriftzeichen; Schriftfarbe,
Unterstreichung (mit Farbe), Betonungszeichen; Effekte (durchgestrichen, doppelt durchgestrichen, hoch-/tiefgestellt, Kapitälchen, Großbuchstaben,
ausgeblendet); Vorschau; „Standard …“ und „Texteffekte …“. Der zweite Reiter hat den Zeichenabstand.

Das Fenster formatiert nichts selbst: Der Editor (Start ▸ Schriftart ↘) und das Fenster „Neue Formatvorlage“ rufen es mit ihren Werten auf und tun
mit dem Ergebnis, was zu ihnen gehört. Schrift für asiatische und komplexe Zeichen steht in der Familienliste hinter der westlichen Schrift: Qt nimmt sie
für Zeichen, die die erste Schrift nicht hat.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QFontDatabase, QIcon
from PySide6.QtWidgets import QCheckBox, QComboBox, QDialog, QFontComboBox, QGroupBox, QLabel, QPushButton, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.bausteine.felder import PT_MM, EinheitFeld, spin
from vcl.oberflaeche.widgets.dialoge.formatierung.text_format import BETONUNG, UNTERSTREICHUNG, TEXTFORMAT_ZEICHEN, groesse_feld, zeichne_absaetze, zu_zeichen
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FENSTER_SCHRIFTART, GROESSE_UNTERSTREICHUNG_BILD, GROESSE_UNTERSTREICHUNG_BILD_HOCH, RAND_DIALOG_GRUPPE, SCHRIFT_HINWEIS
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.menues.dropdown import Schriftauswahl
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_MIN_ZEICHEN, DROPDOWN_ZEICHEN_MITTEL
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte
from vcl.oberflaeche.rendering.wordart import unter_symbol
from vcl.oberflaeche.widgets.dialoge.formatierung.texteffekt_dialog import TexteffektDialog
from vcl.oberflaeche.widgets.bausteine.zustaende import zeige_unter

SCHNITTE = ("Regulär", "Kursiv", "Fett", "Fett Kursiv")
_THEMA = {"+Textkörper": "", "+Überschrift": "", "+Textkörper asiatisch": "", "+Überschrift asiatisch": "", "+Textkörper komplex": "", "+Überschrift komplex": ""}


def zeichen_waehlen(parent, zeichen: dict | None) -> dict | None:
    """Das Schriftart-Fenster für Nummern und Vorlagen. → die gewählten Werte (alle Felder von ``ZEICHEN``) oder None bei „Abbrechen“.
    Wer es aufruft, übernimmt das Ergebnis."""
    d = SchriftartDialog(parent, {**TEXTFORMAT_ZEICHEN, **(zeichen or {})}, umfang="vorlage")
    return d.werte() if d.exec() else None


def _schrift_combo(thema: tuple[str, ...] = ()) -> QFontComboBox:
    """Schriftauswahl; ``thema``: Einträge wie „+Textkörper“ davor (die Vorgabe des Dokuments, hier: keine bestimmte Schrift)."""
    c = Schriftauswahl(); c.setEditable(True)
    for i, t in enumerate(thema):
        c.insertItem(i, t)
    c.zeichen(DROPDOWN_MIN_ZEICHEN)     # breite Schriftnamen machen das Feld nicht breiter
    return c


def _schnitt_combo() -> QComboBox:
    """Auswahlfeld der Schriftschnitte."""
    c = Auswahlfeld(); c.setEditable(True); c.addItems(SCHNITTE)
    c.zeichen(DROPDOWN_ZEICHEN_MITTEL)
    return c


from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.zustaende import gruppe, FormularGitter, UmbruchSchalter, abschnittstitel
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
def _ueberschrift(text: str) -> QLabel:
    """Abschnittsüberschrift."""
    return abschnittstitel(text)


class SchriftartDialog(PanelFaehig, QDialog):
    """Dialog Schriftart."""
    def __init__(self, parent=None, werte: dict | None = None, *, umfang: str = "text"):
        """Baut SchriftartDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Schriftart"); self.resize(*GROESSE_FENSTER_SCHRIFTART)
        self.umfang = umfang
        w = {**TEXTFORMAT_ZEICHEN, **(werte or {})}
        v = spalte("fenster", self)
        self.reiter = AngepassteReiter(); v.addWidget(self.reiter, 1)
        # ---- Karteireiter „Schriftart“
        s = QWidget(); g = FormularGitter(s)
        self.asien, self.schnitt_asien, self.groesse_asien = _schrift_combo(("+Überschrift asiatisch", "+Textkörper asiatisch")), _schnitt_combo(), groesse_feld(variante="dialog")
        self.schrift, self.schnitt, self.groesse = _schrift_combo(("+Überschrift", "+Textkörper")), _schnitt_combo(), groesse_feld(variante="dialog")
        self.komplex, self.schnitt_komplex, self.groesse_komplex = _schrift_combo(("+Überschrift komplex", "+Textkörper komplex")), _schnitt_combo(), groesse_feld(variante="dialog")
        gew = (3, 2, 1)
        g.reihe(("Schriftart:", self.schrift), ("Schriftschnitt:", self.schnitt), ("Größe:", self.groesse), gewichte=gew)
        asiat = QWidget(); ag = FormularGitter(asiat)                       # asiatische und komplexe Schrift: eingeklappt, bis man sie braucht
        ag.reihe(("Schriftart für asiatischen Text:", self.asien), ("Schriftschnitt:", self.schnitt_asien), ("Größe:", self.groesse_asien), gewichte=gew)
        ag.breit(_ueberschrift("Komplexe Schriftzeichen"))
        ag.reihe(("Schriftart:", self.komplex), ("Schriftschnitt:", self.schnitt_komplex), ("Größe:", self.groesse_komplex), gewichte=gew)
        asiat.setVisible(False)
        self.asiat_knopf = werkzeugknopf("standard", "Asiatische und komplexe Schrift", flach=False); self.asiat_knopf.setArrowType(Qt.RightArrow)
        self.asiat_knopf.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); self.asiat_knopf.setAutoRaise(True); self.asiat_knopf.setCheckable(True)
        self.asiat_knopf.toggled.connect(lambda an: (asiat.setVisible(an), self.asiat_knopf.setArrowType(Qt.DownArrow if an else Qt.RightArrow)))
        g.breit(self.asiat_knopf); g.breit(asiat)
        self.farbe = FarbFeld(w["farbe"], "Schriftfarbe", keine_text="Automatisch")
        self.unter = Auswahlfeld(); self.unter.setIconSize(QSize(*GROESSE_UNTERSTREICHUNG_BILD))
        self.unter.setIconSize(QSize(*GROESSE_UNTERSTREICHUNG_BILD_HOCH))
        for k, name in UNTERSTREICHUNG:
            self.unter.addItem(unter_symbol(k, (70, 16), Farbe.GITTER) if k and k != "woerter" else QIcon(), name if k in ("", "woerter") else "", k)
        self.unterfarbe = FarbFeld(w["unterfarbe"], "Farbe der Unterstreichung", keine_text="Automatisch")
        self.betonung = Auswahlfeld()
        for k, name in BETONUNG:
            self.betonung.addItem(name, k)
        g.reihe(("Schriftfarbe:", self.farbe), ("Unterstreichung:", self.unter), ("Farbe:", self.unterfarbe), ("Betonungszeichen:", self.betonung))
        self.effekte = gruppe("Effekte"); eg = FlussLayout(12); eg.setContentsMargins(*RAND_DIALOG_GRUPPE); self.effekte.setLayout(eg)
        namen = (("durch", "Durchgestrichen"), ("doppelt", "Doppelt durchgestrichen"), ("hoch", "Hochgestellt"), ("tief", "Tiefgestellt"),
                 ("kapital", "Kapitälchen"), ("gross", "Großbuchstaben"), ("versteckt", "Ausgeblendet"))
        self.cb = {k: haken("standard", t) for k, t in namen}
        for k, _t in namen:
            eg.addWidget(self.cb[k])
        g.breit(self.effekte)
        self.reiter.addTab(s, "Schriftart")
        # ---- Karteireiter „Zeichenabstand“
        z = QWidget(); zg = FormularGitter(z)
        self.skala = Auswahlfeld(); self.skala.setEditable(True); self.skala.addItems(["200%", "150%", "100%", "90%", "80%", "66%", "50%", "33%"])
        self.abstand_art = Auswahlfeld(); self.abstand_art.addItems(["Normal", "Erweitert", "Schmal"])
        self.abstand_wert = EinheitFeld(0.0, 0.0, 20 * PT_MM, ("mm", "cm", "in", "pt"), "pt", leer_bei_null=True)
        self.pos_art = Auswahlfeld(); self.pos_art.addItems(["Normal", "Höher", "Tiefer"])
        self.pos_wert = EinheitFeld(0.0, 0.0, 100 * PT_MM, ("mm", "cm", "in", "pt"), "pt", leer_bei_null=True)
        self.kerning = UmbruchSchalter("Einschalten"); self.kern_ab = spin(0.0, 0.0, 200.0, "", 0.5, 1)
        self.raster = UmbruchSchalter("Bei Dokumentrasterdefinition am Raster ausrichten")
        zg.reihe(("Skalieren:", self.skala), ("Abstand:", self.abstand_art), ("Von:", self.abstand_wert), ("Position:", self.pos_art), ("Von:", self.pos_wert))
        zg.reihe(("Unterschneidung:", self.kerning), ("Ab (Punkte und größer):", self.kern_ab))
        zg.breit(self.raster)
        self.reiter.addTab(z, "Zeichenabstand")
        # ---- Vorschau, Hinweis, Knöpfe
        v.addWidget(QLabel("Vorschau"))
        self.vorschau = VorschauFlaeche(self._male, 44); v.addWidget(self.vorschau)
        self._w = dict(TEXTFORMAT_ZEICHEN)
        self.hinweis = QLabel(); self.hinweis.setWordWrap(True); hinweis_stil(self.hinweis, klein=True)
        v.addWidget(self.hinweis)
        self.standard_knopf = knopf("standard", "Standard …", name="Standard …", tooltip="Diese Schrift für neue Dokumente merken")
        self.standard_knopf.clicked.connect(self._standard)
        self.effekt_knopf = knopf("standard", "Texteffekte …", aktion=self._texteffekte)
        fussleiste(self, v, self.standard_knopf, self.effekt_knopf)
        if umfang == "vorlage":                                     # in der Formatvorlage hat „Format ▸ Texteffekte …“ ihren eigenen Platz
            self.effekt_knopf.setVisible(False); self.standard_knopf.setVisible(False)
        self._effekt = None
        self._als_standard = False
        self.setze(w)
        for sig in (self.asien.currentTextChanged, self.schrift.currentTextChanged, self.komplex.currentTextChanged,
                    self.schnitt_asien.currentTextChanged, self.schnitt.currentTextChanged, self.schnitt_komplex.currentTextChanged,
                    self.groesse_asien.currentTextChanged, self.groesse.currentTextChanged, self.groesse_komplex.currentTextChanged,
                    self.farbe.farbeGeaendert, self.unter.currentIndexChanged, self.unterfarbe.farbeGeaendert, self.betonung.currentIndexChanged,
                    self.abstand_art.currentIndexChanged, self.abstand_wert.valueChanged, self.kerning.toggled, self.skala.currentTextChanged,
                    self.pos_art.currentIndexChanged, self.pos_wert.valueChanged, self.kern_ab.valueChanged, self.raster.toggled):
            sig.connect(lambda *_: self._neu())
        for c in self.cb.values():
            c.toggled.connect(lambda *_: self._neu())
        for a, b in (("hoch", "tief"), ("tief", "hoch"), ("kapital", "gross"), ("gross", "kapital"), ("durch", "doppelt"), ("doppelt", "durch")):
            self.cb[a].toggled.connect(lambda an, b=b: an and self.cb[b].setChecked(False))
        self._neu()

    # ---- Werte
    @staticmethod
    def _schnitt_setzen(c: QComboBox, fett: bool, kursiv: bool) -> None:
        """Schriftschnitt anzeigen."""
        c.setCurrentText("Fett Kursiv" if fett and kursiv else "Fett" if fett else "Kursiv" if kursiv else "Regulär")

    @staticmethod
    def _schnitt_lesen(t: str) -> tuple[bool, bool]:
        """Fett und kursiv aus dem Schnittnamen."""
        t = t.lower()
        return "fett" in t, "kursiv" in t

    @staticmethod
    def _groesse_lesen(t: str) -> float:
        """Schriftgröße aus dem Text."""
        try:
            return float(t.replace(",", "."))
        except ValueError:
            return 0.0

    @staticmethod
    def _groesse_setzen(c: QComboBox, g: float) -> None:
        """Schriftgröße anzeigen."""
        c.setCurrentText(f"{g:g}".replace(".", ",") if g else "")

    def setze(self, w: dict) -> None:
        """Felder mit den Werten füllen."""
        self._schrift_gesetzt = bool(w["schrift"])
        self.schrift.setCurrentText(w["schrift"] or "+Textkörper")
        self.asien.setCurrentText(w["schrift_asien"] or "+Textkörper asiatisch"); self.komplex.setCurrentText(w["schrift_komplex"] or "+Textkörper komplex")
        self._schnitt_setzen(self.schnitt, w["fett"], w["kursiv"])
        self.schnitt_asien.setCurrentText(w["schnitt_asien"] or "Regulär"); self.schnitt_komplex.setCurrentText(w["schnitt_komplex"] or "Regulär")
        self._groesse_setzen(self.groesse, w["groesse"]); self._groesse_setzen(self.groesse_asien, w["groesse_asien"] or w["groesse"])
        self._groesse_setzen(self.groesse_komplex, w["groesse_komplex"] or w["groesse"])
        self.unter.setCurrentIndex(max(0, self.unter.findData(w["unter"])))
        self.betonung.setCurrentIndex(max(0, self.betonung.findData(w["betonung"])))
        for k, c in self.cb.items():
            c.setChecked(bool(w.get(k)))
        a = w["abstand"]
        self.abstand_art.setCurrentIndex(0 if not a else 1 if a > 0 else 2)
        self.abstand_wert.setValue(abs(a) * PT_MM)
        p_ = w["position"]
        self.pos_art.setCurrentIndex(0 if not p_ else 1 if p_ > 0 else 2); self.pos_wert.setValue(abs(p_) * PT_MM)
        self.skala.setCurrentText(f"{w['skala']:g}%")
        self.kerning.setChecked(w["kern_ab"] > 0); self.kern_ab.setValue(w["kern_ab"]); self.raster.setChecked(bool(w["raster"]))
        self.farbe.setFarbe(w["farbe"]); self.unterfarbe.setFarbe(w["unterfarbe"])

    def werte(self) -> dict:
        """Eingaben des Dialogs."""
        fett, kursiv = self._schnitt_lesen(self.schnitt.currentText())
        a = {0: 0.0, 1: 1.0, 2: -1.0}[self.abstand_art.currentIndex()] * self.abstand_wert.value() / PT_MM
        pos = {0: 0.0, 1: 1.0, 2: -1.0}[self.pos_art.currentIndex()] * self.pos_wert.value() / PT_MM
        name = self.schrift.currentText().strip()
        w = {"schrift": "" if (name in _THEMA or not name or not self._schrift_gesetzt) else name, "fett": fett, "kursiv": kursiv,
             "groesse": self._groesse_lesen(self.groesse.currentText()), "farbe": self.farbe.farbe, "unter": self.unter.currentData() or "",
             "unterfarbe": self.unterfarbe.farbe, "abstand": a, "kerning": True, "betonung": self.betonung.currentData() or "",
             "position": pos, "skala": self._groesse_lesen(self.skala.currentText().replace("%", "")) or 100.0, "raster": self.raster.isChecked(),
             "kern_ab": self.kern_ab.value() if self.kerning.isChecked() else 0.0}
        for art, schrift, schnitt, gr in (("asien", self.asien, self.schnitt_asien, self.groesse_asien), ("komplex", self.komplex, self.schnitt_komplex, self.groesse_komplex)):
            t = schrift.currentText().strip()
            w[f"schrift_{art}"] = "" if t in _THEMA else t
            w[f"schnitt_{art}"] = "" if schnitt.currentText() == "Regulär" else schnitt.currentText()
            w[f"groesse_{art}"] = 0.0 if self._groesse_lesen(gr.currentText()) == w["groesse"] else self._groesse_lesen(gr.currentText())
        w.update({k: c.isChecked() for k, c in self.cb.items()})
        if self._effekt is not None:                       # nur wenn im Fenster „Texteffekte“ etwas geändert wurde
            w["effekt"] = self._effekt
        if self._als_standard:
            w["als_standard"] = True
        return w

    _schrift_gesetzt = False

    def _texteffekte(self) -> None:
        """Texteffektdialog öffnen."""
        d = TexteffektDialog(self, {**(self._effekt or {}), "farbe": self.farbe.farbe})

        def fertig() -> None:
            """Effekte übernehmen."""
            self._effekt = d.werte()
            self.farbe.setFarbe(self._effekt["farbe"]); self._neu()
        zeige_unter(self, d, fertig)

    def _standard(self) -> None:
        """„Standard …“: diese Schrift gilt künftig für neue Dokumente (der Aufrufer speichert sie)."""
        from PySide6.QtWidgets import QMessageBox
        if QMessageBox.question(self, "Standard", "Die gewählte Schrift als Standard für neue Dokumente festlegen?") == QMessageBox.Yes:
            self._als_standard = True
            self.accept()

    def _neu(self) -> None:
        """Vorschau nachführen."""
        self._schrift_gesetzt = True
        self.unterfarbe.setEnabled(bool(self.unter.currentData()))
        self.abstand_wert.setEnabled(self.abstand_art.currentIndex() != 0); self.pos_wert.setEnabled(self.pos_art.currentIndex() != 0)
        self.kern_ab.setEnabled(self.kerning.isChecked())
        w = self.werte()
        fam = w["schrift"] or self.schrift.currentText()
        self.hinweis.setText("" if (not w["schrift"] or fam in QFontDatabase.families()) else
                             "Diese Schriftart wurde nicht installiert. Es wird die ähnlichste verfügbare Schriftart zum Drucken verwendet.")
        self.hinweis.setVisible(bool(self.hinweis.text()))
        self._w = w
        self.vorschau.update()

    def _male(self, p, rect) -> None:
        """Schriftvorschau zeichnen."""
        w = self._w
        f = {k: v for k, v in zu_zeichen(w).items() if v is not None}
        f["groesse_pt"] = min(26.0, max(7.0, w.get("groesse") or 12.0))
        f.setdefault("schrift", "Liberation Sans")
        if not w.get("farbe"):
            f["farbe"] = Farbe.SYMBOL
        zeichne_absaetze(p, rect, [({"ausrichtung": "mitte"}, f, "Lunivo entspannt die Arbeit AaBbCc")], mittig=True)
