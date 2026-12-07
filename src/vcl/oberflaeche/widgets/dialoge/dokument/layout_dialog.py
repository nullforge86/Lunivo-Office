"""Das Fenster „Layout“ für Bilder und Formen: Position, Textumbruch, Größe — nach der Vorlage.

    d = LayoutDialog(parent, werte)
    if d.exec(): neu = d.werte()

``werte`` und der Rückgabewert sind ein Wörterbuch (siehe ``STANDARD``); das Fenster verändert nichts selbst. Wer es aufruft
(``vcl/oberflaeche/rendering/formen/bildbearbeitung/bildlayout.py``), liest die Werte vom Bild und schreibt sie zurück. Alle Längen sind in Millimetern; angezeigt wird in der
Einheit der Oberfläche über ``EinheitFeld``.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

import copy

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QButtonGroup, QComboBox, QDialog, QDoubleSpinBox, QGroupBox, QLabel, QPushButton, QRadioButton, QWidget

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.felder import KachelFeld
from vcl.oberflaeche.widgets.bausteine.felder import EinheitFeld
from vcl.oberflaeche.widgets.bausteine.symbole import ARTEN, umbruch_zeichner
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_KACHELFELD_STANDARD, RAND_DIALOG_GRUPPE
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

BEZUG_H = [("spalte", "Spalte"), ("rand", "Seitenrand"), ("seite", "Seite")]
BEZUG_V = [("absatz", "Absatz"), ("rand", "Seitenrand"), ("seite", "Seite")]
AUSR_H = [("links", "Links"), ("zentriert", "Zentriert"), ("rechts", "Rechts")]
AUSR_V = [("oben", "Oben"), ("zentriert", "Zentriert"), ("unten", "Unten")]
BUCH = [("innen", "Innen"), ("aussen", "Außen")]
ZEILEN = [("beide", "Beide Seiten"), ("links", "Nur links"), ("rechts", "Nur rechts"), ("groesste", "Nur größte Seite")]
UMFLIESSEND = ("quadrat", "passend", "transparent")                 # nur hier gelten „Zeilenumbruch“ und „Abstand zum Text“

from vcl.oberflaeche.rendering.formen.bildbearbeitung import STANDARD  # noqa: E402


def _combo(eintraege, aktuell) -> QComboBox:
    """Auswahlfeld mit Einträgen."""
    c = Auswahlfeld()
    for schl, text in eintraege:
        c.addItem(text, schl)
    c.setCurrentIndex(max(0, c.findData(aktuell)))
    return c


def _zeile(g: FormularGitter, _r: int, radio: QRadioButton, *rest) -> None:
    """Eine Wahlzeile: der Knopf mit seinem Feld, dahinter (falls da) „Beschriftung + Feld“ — nebeneinander oder untereinander, je nach Breite."""
    g.zeile(radio, rest[0])
    if len(rest) >= 3:
        g.zeile(rest[1], rest[2])


from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.zustaende import gruppe, FormularGitter, UmbruchSchalter
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
class LayoutDialog(PanelFaehig, QDialog):
    """Dialog für Position, Textumbruch und Größe eines Objekts."""
    def __init__(self, parent=None, werte: dict | None = None):
        """Baut LayoutDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Layout")
        w = copy.deepcopy(STANDARD)
        for k, v in (werte or {}).items():
            if isinstance(v, dict) and isinstance(w.get(k), dict):
                w[k].update(v)
            else:
                w[k] = v
        self._w = w
        v = _spalte("standard", self)
        self.reiter = AngepassteReiter(); v.addWidget(self.reiter)
        self._position(w); self._umbruch(w); self._groesse(w)
        self.ok = fussleiste(self, v)
        self._pruefen()

    # ---- Reiter Position ---------------------------------------------------------------------------------------------------
    def _achse(self, titel: str, w: dict, waagerecht: bool) -> dict:
        """Eingaben für eine Achse der Position."""
        box = gruppe(titel); g = FormularGitter(box); g.setContentsMargins(*RAND_DIALOG_GRUPPE)
        grp = QButtonGroup(self)
        ausr_liste, bezug = (AUSR_H, BEZUG_H) if waagerecht else (AUSR_V, BEZUG_V)
        f: dict = {}
        r = 0
        f["r_ausr"] = option("standard", "Ausrichtung")
        f["ausr"] = _combo(ausr_liste, w["ausr"])
        f["bezug_ausr"] = _combo(bezug, w["bezug_ausr"])
        _zeile(g, r, f["r_ausr"], f["ausr"], QLabel("relativ zu"), f["bezug_ausr"]); r += 1
        if waagerecht:
            f["r_buch"] = option("standard", "Buchlayout")
            f["buch"] = _combo(BUCH, w["buch"])
            f["bezug_buch"] = _combo([("rand", "Seitenrand"), ("seite", "Seite")], w["bezug_buch"])
            _zeile(g, r, f["r_buch"], f["buch"], QLabel("von"), f["bezug_buch"]); r += 1
        f["r_abs"] = option("standard", "Absolute Position")
        f["mm"] = EinheitFeld(w["mm"], -2000.0, 2000.0, ("mm", "cm", "in", "pt"))
        f["bezug_abs"] = _combo(bezug, w["bezug_abs"])
        _zeile(g, r, f["r_abs"], f["mm"], QLabel("Rechts von" if waagerecht else "unterhalb"), f["bezug_abs"]); r += 1
        f["r_rel"] = option("standard", "Relative Position")
        f["proz"] = QDoubleSpinBox(); f["proz"].setRange(-100, 200); f["proz"].setSuffix(" %"); f["proz"].setValue(w["proz"])
        f["bezug_rel"] = _combo([b for b in bezug if b[0] != "absatz"], w["bezug_rel"])
        _zeile(g, r, f["r_rel"], f["proz"], QLabel("relativ zu" if waagerecht else "gemessen von"), f["bezug_rel"])
        radios = [k for k in ("r_ausr", "r_buch", "r_abs", "r_rel") if k in f]
        for k in radios:
            grp.addButton(f[k])
        modus = {"ausr": "r_ausr", "buch": "r_buch", "abs": "r_abs", "rel": "r_rel"}.get(w["modus"], "r_abs")
        f.get(modus, f["r_abs"]).setChecked(True)
        f["box"] = box
        for k in radios:
            f[k].toggled.connect(lambda _=False, f=f: self._achse_ein(f))
        self._achse_ein(f)
        return f

    @staticmethod
    def _achse_ein(f: dict) -> None:
        """Nur die Felder der gewählten Zeile sind bedienbar (wie in der Vorlage)."""
        for radio, felder in (("r_ausr", ("ausr", "bezug_ausr")), ("r_buch", ("buch", "bezug_buch")), ("r_abs", ("mm", "bezug_abs")),
                              ("r_rel", ("proz", "bezug_rel"))):
            if radio in f:
                for k in felder:
                    f[k].setEnabled(f[radio].isChecked())

    def _position(self, w: dict) -> None:
        """Reiter Position."""
        seite = QWidget(); v = _spalte("standard", seite)
        self.h = self._achse("Horizontal", w["h"], True); self.v = self._achse("Vertikal", w["v"], False)
        v.addWidget(self.h["box"]); v.addWidget(self.v["box"])
        opt = gruppe("Optionen"); g = FormularGitter(opt); g.setContentsMargins(*RAND_DIALOG_GRUPPE)
        self.mit_text = UmbruchSchalter("Objekt mit Text verschieben"); self.mit_text.setChecked(w["mit_text"])
        self.ueberlappen = UmbruchSchalter("Überlappen zulassen"); self.ueberlappen.setChecked(w["ueberlappen"])
        self.verankern = UmbruchSchalter("Verankern"); self.verankern.setChecked(w["verankern"])
        tabelle = UmbruchSchalter("Layout in Tabellenzelle"); tabelle.setChecked(True); tabelle.setEnabled(False)       # wie in der Vorlage grau
        for x in (self.mit_text, self.ueberlappen, self.verankern, tabelle):
            g.breit(x)
        v.addWidget(opt); v.addStretch(1)
        self.reiter.addTab(seite, "Position")

    # ---- Reiter Textumbruch ------------------------------------------------------------------------------------------------
    def _umbruch(self, w: dict) -> None:
        """Reiter Textumbruch."""
        seite = QWidget(); v = _spalte("standard", seite)
        box = gruppe("Umbruchart"); bv = _spalte("standard", box)
        self.kacheln = KachelFeld(spalten=4, groesse=QSize(*GROESSE_KACHELFELD_STANDARD), fliessend=True)
        for schl, text in ARTEN:
            self.kacheln.hinzu(schl, text, umbruch_zeichner(schl))
        self.kacheln.setze(w["umbruch"]); self.kacheln.gewaehlt.connect(lambda _k: self._pruefen())
        bv.addWidget(self.kacheln); v.addWidget(box)
        zb = gruppe("Zeilenumbruch"); zh = FlussLayout(14); zh.setContentsMargins(*RAND_DIALOG_GRUPPE); zb.setLayout(zh)
        self.zeilen = {}
        gr = QButtonGroup(self)
        for schl, text in ZEILEN:
            r = option("standard", text, an=w["zeilen"] == schl, gruppe=gr); zh.addWidget(r); self.zeilen[schl] = r
        v.addWidget(zb); self._zeilen_box = zb
        ab = gruppe("Abstand zum Text"); ag = FormularGitter(ab); ag.setContentsMargins(*RAND_DIALOG_GRUPPE)
        self.abstand = {}
        for i, (schl, text) in enumerate((("oben", "Oben"), ("links", "Links"), ("unten", "Unten"), ("rechts", "Rechts"))):
            f = EinheitFeld(w["abstand"][schl], 0.0, 200.0, ("mm", "cm", "in", "pt"))
            self.abstand[schl] = f
            ag.zeile(text + ":", f)
        v.addWidget(ab); self._abstand_box = ab; v.addStretch(1)
        self.reiter.addTab(seite, "Textumbruch")

    # ---- Reiter Größe ------------------------------------------------------------------------------------------------------
    def _mass(self, titel: str, w: dict) -> dict:
        """Eingaben für ein Maß, absolut oder relativ."""
        box = gruppe(titel); g = FormularGitter(box); g.setContentsMargins(*RAND_DIALOG_GRUPPE)
        f = {"r_abs": option("standard", "Absolut"), "mm": EinheitFeld(w["mm"], 1.0, 3000.0, ("mm", "cm", "in", "pt")),
             "r_rel": option("standard", "Relativ"), "proz": QDoubleSpinBox(), "bezug": _combo([("seite", "Seite"), ("rand", "Seitenrand")], w["bezug"])}
        f["proz"].setRange(1, 1000); f["proz"].setSuffix(" %"); f["proz"].setValue(w["proz"] or 100)
        gr = QButtonGroup(self); gr.addButton(f["r_abs"]); gr.addButton(f["r_rel"])
        (f["r_rel"] if w["modus"] == "rel" else f["r_abs"]).setChecked(True)
        _zeile(g, 0, f["r_abs"], f["mm"]); _zeile(g, 1, f["r_rel"], f["proz"], QLabel("relativ zu"), f["bezug"])

        def ein(_=False, f=f):
            """Felder je nach Art freigeben."""
            f["mm"].setEnabled(f["r_abs"].isChecked()); f["proz"].setEnabled(f["r_rel"].isChecked()); f["bezug"].setEnabled(f["r_rel"].isChecked())
        f["r_abs"].toggled.connect(ein); ein()
        f["box"] = box
        return f

    def _groesse(self, w: dict) -> None:
        """Reiter Größe."""
        seite = QWidget(); v = _spalte("standard", seite)
        self.hoehe = self._mass("Höhe", w["hoehe"]); self.breite = self._mass("Breite", w["breite"])
        v.addWidget(self.hoehe["box"]); v.addWidget(self.breite["box"])
        d = gruppe("Drehen"); dh = FormularGitter(d); dh.setContentsMargins(*RAND_DIALOG_GRUPPE)
        self.drehung = QDoubleSpinBox(); self.drehung.setRange(-360, 360); self.drehung.setSuffix(" °"); self.drehung.setValue(w["drehung"])
        dh.zeile("Drehung:", self.drehung); v.addWidget(d)
        s = gruppe("Skalieren"); sg = FormularGitter(s); sg.setContentsMargins(*RAND_DIALOG_GRUPPE)
        self.skal_h = QDoubleSpinBox(); self.skal_b = QDoubleSpinBox()
        for x in (self.skal_h, self.skal_b):
            x.setRange(1, 1000); x.setSuffix(" %"); x.setValue(100)
        sg.zeile("Höhe:", self.skal_h); sg.zeile("Breite:", self.skal_b)
        self.sperren = UmbruchSchalter("Seitenverhältnis sperren"); self.sperren.setChecked(w["sperren"])
        self.skal_original = UmbruchSchalter("Relativ zur Originalbildgröße"); self.skal_original.setChecked(w["skal_original"])
        sg.breit(self.sperren); sg.breit(self.skal_original)
        v.addWidget(s)
        o = gruppe("Originalgröße"); og = FormularGitter(o); og.setContentsMargins(*RAND_DIALOG_GRUPPE)
        self._orig_b, self._orig_h = w["original"]
        self._start_b, self._start_h = self.breite["mm"].value(), self.hoehe["mm"].value()      # Größe beim Öffnen: Bezug, wenn „Relativ zur Originalbildgröße“ aus ist
        self.orig_text = QLabel(); og.breit(self.orig_text)
        zur = knopf("standard", "Zurücksetzen", aktion=self._zuruecksetzen); og.breit(zur)
        v.addWidget(o); v.addStretch(1)
        self.reiter.addTab(seite, "Größe")
        self._skal_nachziehen(); self._orig_anzeigen()
        self.hoehe["mm"].valueChanged.connect(lambda _=0: self._groesse_geaendert(True))
        self.breite["mm"].valueChanged.connect(lambda _=0: self._groesse_geaendert(False))
        self.skal_original.toggled.connect(lambda _=False: self._skal_nachziehen())
        self.skal_h.valueChanged.connect(lambda _=0: self._skal_geaendert(True)); self.skal_b.valueChanged.connect(lambda _=0: self._skal_geaendert(False))

    def _orig_anzeigen(self) -> None:
        """Originalgröße anzeigen."""
        f = self.hoehe["mm"]._faktor()
        kurz = self.hoehe["mm"].einheit.currentText()
        self.orig_text.setText(f"Höhe: {self._orig_h * f:.2f} {kurz}      Breite: {self._orig_b * f:.2f} {kurz}")

    def _skal_nachziehen(self) -> None:
        """Die Skalierung in Prozent aus der aktuellen Größe im Verhältnis zur Originalgröße."""
        bb, bh = self._skal_bezug()
        self._block = True
        self.skal_h.setValue(round(self.hoehe["mm"].value() / max(0.1, bh) * 100, 1))
        self.skal_b.setValue(round(self.breite["mm"].value() / max(0.1, bb) * 100, 1))
        self._block = False

    def _skal_bezug(self) -> tuple[float, float]:
        """Wovon die Prozente gelten: die Originalgröße des Bildes — oder die Größe beim Öffnen, wenn „Relativ zur Originalbildgröße“ aus ist."""
        return (self._orig_b, self._orig_h) if self.skal_original.isChecked() else (self._start_b, self._start_h)

    _block = False

    def _groesse_geaendert(self, hoehe: bool = True) -> None:
        """Höhe oder Breite getippt: bei gesperrtem Seitenverhältnis zieht das andere Maß mit."""
        if self._block:
            return
        if self.sperren.isChecked():
            quelle, ziel = (self.hoehe["mm"], self.breite["mm"]) if hoehe else (self.breite["mm"], self.hoehe["mm"])
            verh = (self._orig_b / max(0.1, self._orig_h)) if self.skal_original.isChecked() else (self._start_b / max(0.1, self._start_h))
            ziel_mm = quelle.value() * (verh if hoehe else 1 / verh)
            self._block = True; ziel.setValue(ziel_mm); self._block = False
        self._skal_nachziehen()

    def _skal_geaendert(self, hoehe: bool) -> None:
        """Maße nach geänderter Skalierung nachführen."""
        if self._block:
            return
        self._block = True
        if self.sperren.isChecked():
            (self.skal_b if hoehe else self.skal_h).setValue((self.skal_h if hoehe else self.skal_b).value())
        bb, bh = self._skal_bezug()
        self.hoehe["mm"].setValue(bh * self.skal_h.value() / 100); self.breite["mm"].setValue(bb * self.skal_b.value() / 100)
        self._block = False

    def _zuruecksetzen(self) -> None:
        """Größe auf das Original zurücksetzen."""
        self._block = True
        self.hoehe["mm"].setValue(self._orig_h); self.breite["mm"].setValue(self._orig_b); self.drehung.setValue(0)
        self._block = False
        self._skal_nachziehen()

    def _pruefen(self) -> None:
        """Zeilenumbruch und Abstand zum Text gelten nur bei Quadrat, Passend und Transparent."""
        an = self.kacheln.aktuell() in UMFLIESSEND
        self._zeilen_box.setEnabled(an); self._abstand_box.setEnabled(an)
        frei = self.kacheln.aktuell() in ("hinter", "vor")
        self.mit_text.setEnabled(not frei)

    # ---- Ergebnis ----------------------------------------------------------------------------------------------------------
    @staticmethod
    def _achse_lesen(f: dict) -> dict:
        """Angaben einer Achse auslesen."""
        modus = "ausr" if f["r_ausr"].isChecked() else "buch" if f.get("r_buch") is not None and f["r_buch"].isChecked() else \
            "rel" if f["r_rel"].isChecked() else "abs"
        out = {"modus": modus, "ausr": f["ausr"].currentData(), "bezug_ausr": f["bezug_ausr"].currentData(), "mm": f["mm"].value(),
               "bezug_abs": f["bezug_abs"].currentData(), "proz": f["proz"].value(), "bezug_rel": f["bezug_rel"].currentData()}
        if "buch" in f:
            out["buch"] = f["buch"].currentData(); out["bezug_buch"] = f["bezug_buch"].currentData()
        return out

    @staticmethod
    def _mass_lesen(f: dict) -> dict:
        """Angaben eines Maßes auslesen."""
        return {"modus": "rel" if f["r_rel"].isChecked() else "abs", "mm": f["mm"].value(), "proz": f["proz"].value(), "bezug": f["bezug"].currentData()}

    def werte(self) -> dict:
        """Alle Eingaben des Dialogs."""
        return {"umbruch": self.kacheln.aktuell() or "textfluss", "zeilen": next((k for k, r in self.zeilen.items() if r.isChecked()), "beide"),
                "abstand": {k: f.value() for k, f in self.abstand.items()}, "h": self._achse_lesen(self.h), "v": self._achse_lesen(self.v),
                "mit_text": self.mit_text.isChecked(), "ueberlappen": self.ueberlappen.isChecked(), "verankern": self.verankern.isChecked(),
                "breite": self._mass_lesen(self.breite), "hoehe": self._mass_lesen(self.hoehe), "drehung": self.drehung.value(),
                "sperren": self.sperren.isChecked(), "skal_original": self.skal_original.isChecked(), "original": (self._orig_b, self._orig_h)}
