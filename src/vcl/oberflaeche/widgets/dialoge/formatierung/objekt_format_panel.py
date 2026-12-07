"""Objekt format panel: aus ``vcl.oberflaeche.widgets.dialoge.formatierung.objektformat_panel`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget
import writer.funktionen.objekte as M
from vcl.oberflaeche.rendering import wordart as T
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.zustaende import UmbruchSchalter
from vcl.oberflaeche.widgets.menues.objektmenues import Linie, LinienWahl
from vcl.oberflaeche.widgets.menues.objektmenues import TEXTUREN
from vcl.oberflaeche.widgets.bausteine.felder import SchiebeFeld
from vcl.oberflaeche.widgets.dialoge.formatierung.texteffekt_dialog_hilfen import Abschnitt
from vcl.oberflaeche.widgets.dialoge.formatierung.texteffekt_panel import TexteffektPanel
from writer.anbindung import objekt_striche
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld, MenueListe
from vcl.oberflaeche.widgets.dialoge.formatierung.objektformat_panel_hilfen import _DreiDUntereinander, _Felder, TextPanel
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


STRICHE = [k for k, _name in objekt_striche()]                                    # die eine Liste der Strichlinien (vcl/oberflaeche/rendering/formen/flaechen/linie.py)


WEICH_STUFEN = (1, 2.5, 5, 10, 25, 50)


class ObjektFormatPanel(_DreiDUntereinander, TexteffektPanel):
    """Panel zum Formatieren von Objekten: Füllung, Linie und Effekte."""
    MIT_ABSCHLUSS = True
    TEXT_KLASSE = TextPanel                      # die Textoptionen; ein Panel mit mehr Feldern (Diagramm) setzt eine eigene Klasse
    TITEL = ("Füllung und Linie", "Effekte")
    bild_gewuenscht = Signal()                    # „Bild …“ als Füllung: der Aufrufer fragt nach der Datei
    text_geaendert = Signal(dict)                 # Änderung in den Textoptionen (Format von ``vcl/oberflaeche/rendering/wordart/texteffekt.py``)

    def __init__(self, parent=None, werte: dict | None = None):
        """Baut ObjektFormatPanel auf."""
        super().__init__(parent, werte)
        v = self.layout()
        v.removeWidget(self.reiter)
        self.text_panel = self.TEXT_KLASSE(self)                               # TEXTOPTIONEN: derselbe Aufbau, wirkt auf den Text im Objekt
        self.optionen = AngepassteReiter()                                      # die Hauptreiter: Formoptionen / Textoptionen (ein Panel darauf kann ein Eckelement anfügen)
        self.optionen.addTab(self.reiter, "Formoptionen"); self.optionen.addTab(self.text_panel, "Textoptionen")
        v.addWidget(self.optionen, 1)
        self.text_panel.geaendert.connect(self.text_geaendert)

    def optionen_waehlen(self, i: int) -> None:
        """0 = Formoptionen (Füllung und Linie, Effekte des Objekts), 1 = Textoptionen (Text im Objekt)."""
        self.optionen.setCurrentIndex(i)

    def setze_text(self, werte: dict) -> None:
        """Die Textoptionen mit den Werten des Textes im Objekt füllen (meldet nichts)."""
        self.text_panel.setze({**T.EFFEKT, **werte})

    def text_werte(self) -> dict:
        """Werte der Textformatierung."""
        return self.text_panel.werte()

    @staticmethod
    def _tab_icon(t: str, unterstrichen: bool):
        """Die Reiter-Symbole aus dem Katalog (gut sichtbar in beiden Designs): Farbeimer (Füllung und Linie) und Funken (Effekte)."""
        return symbole.symbolbild("farbe" if unterstrichen else "sparkles", ICON_NORMAL)

    # ---- Erweiterungen für Panels, die auf diesem aufbauen (Diagramm): zusätzliche Auswahlpunkte und Felder in „Füllung“ und „Linie“
    def _zusatz_radios(self, abschnitt: str) -> list:
        """Weitere Auswahlpunkte am Ende der Liste („fuell“ oder „linie“)."""
        return []

    def _zusatz_felder(self, abschnitt: str, a: Abschnitt) -> None:
        """Weitere Felder am Ende des Abschnitts („fuell“ oder „linie“)."""

    # ---- Seite 1: Füllung und Linie ------------------------------------------------------------------------------------------
    def _seite_fuellung(self, w: dict) -> QWidget:
        """Reiter Füllung und Linie."""
        seite = QWidget(); v = _spalte("abschnitt", seite)
        self.a_fuell = Abschnitt("Füllung")
        self.r_keine, self.r_farbe, self.r_verlauf = option("standard", "Keine Füllung"), option("standard", "Einfarbige Füllung"), option("standard", "Farbverlauf")
        self.r_textur, self.r_muster = option("standard", "Strukturfüllung"), option("standard", "Musterfüllung")
        self.r_bild = option("standard", "Bildfüllung")
        self.a_fuell.auswahl(self.r_keine, self.r_farbe, self.r_verlauf, self.r_textur, self.r_muster, self.r_bild, *self._zusatz_radios("fuell"))
        self.g_farbe, self.g_verlauf, self.g_textur, self.g_muster, self.g_bild = (_Felder() for _ in range(5))     # je Füllungsart nur ihre Felder
        self.farbe = FarbFeld(Farbe.BLAU, "Füllfarbe", keine_text="Automatisch")
        self.g_farbe.zeile("Farbe:", self.farbe)
        self.v1, self.v2 = FarbFeld(Farbe.BLAU_DUNKEL, "Dunkle Farbe"), FarbFeld(Farbe.BLAU_HELL, "Helle Farbe")
        self.g_verlauf.zeile("Farbe 1:", self.v1); self.g_verlauf.zeile("Farbe 2:", self.v2)
        self.textur = Auswahlfeld()
        for schl, name in TEXTUREN:
            self.textur.addItem(name, schl)
        self.g_textur.zeile("Struktur:", self.textur)
        self.muster = Auswahlfeld()
        for schl, name, _o in M.muster_vorlagen():
            if schl != "loeschen":
                self.muster.addItem(M.name_von(schl), schl)
        self.m_farbe = FarbFeld(Farbe.TINTE, "Musterfarbe")
        self.g_muster.zeile("Muster:", self.muster); self.g_muster.zeile("Musterfarbe:", self.m_farbe)
        self.bild_knopf = knopf("standard", "Bild wählen …", aktion=self.bild_gewuenscht)
        self.g_bild.zeile("Bild:", self.bild_knopf)
        self._zusatz_felder("fuell", self.a_fuell)
        for g in (self.g_farbe, self.g_verlauf, self.g_textur, self.g_muster, self.g_bild):
            self.a_fuell.breit(g)
        v.addWidget(self.a_fuell)
        # Linie
        self.a_kontur = Abschnitt("Linie")
        self.k_keine, self.k_linie = option("standard", "Keine Linie"), option("standard", "Durchgezogene Linie")
        self.a_kontur.auswahl(self.k_keine, self.k_linie, *self._zusatz_radios("linie"))
        self.g_lin_wahl, self.g_lin_verlauf, self.g_lin_form = _Felder(), _Felder(), _Felder()        # Art · Stärke · Farbe in einer Zeile · Farbverlauf · weitere Form
        self.k_wahl = LinienWahl(Linie(Farbe.SCHWARZ, 1.0, "einfach"), arten=STRICHE, frei=True)
        self.k_farbe, self.k_art = self.k_wahl.farbe, self.k_wahl.art
        self.g_lin_wahl.breit(self.k_wahl)
        self._zusatz_felder("linie", self.a_kontur)
        for g in (self.g_lin_wahl, self.g_lin_verlauf, self.g_lin_form):
            self.a_kontur.breit(g)
        v.addWidget(self.a_kontur)
        v.addStretch(1)
        for r in (self.r_keine, self.r_farbe, self.r_verlauf, self.r_textur, self.r_muster, self.r_bild, self.k_keine, self.k_linie):
            r.toggled.connect(self._neu)
        # Jedes Feld ist bedienbar: wer es ändert, wählt damit die dazugehörige Füllung bzw. Linie
        for sig, radio in ((self.v1.farbeGeaendert, self.r_verlauf), (self.v2.farbeGeaendert, self.r_verlauf),
                           (self.textur.currentIndexChanged, self.r_textur), (self.muster.currentIndexChanged, self.r_muster),
                           (self.m_farbe.farbeGeaendert, self.r_muster)):
            sig.connect(lambda *_, r=radio: (r.setChecked(True), self._neu()))
        self.farbe.farbeGeaendert.connect(self._farbe_gewaehlt)
        self.k_wahl.geaendert.connect(lambda *_: (self.k_linie.setChecked(True), self._neu()))
        return seite

    def _farbe_gewaehlt(self, c: str) -> None:
        """„Keine Farbe“ in der Palette wählt die Füllungsart ohne Farbe (Keine bzw. Automatische Füllung)."""
        (self.r_farbe if c else getattr(self, "r_auto", self.r_keine)).setChecked(True)
        self._neu()

    # Linienstärke in pt: die Stärke steht in der Auswahlzeile (``LinienWahl``), nach außen bleibt der Wert in pt
    def _k_breite(self) -> float:
        """Gewählte Konturbreite."""
        return float(self.k_wahl.breite.currentData())

    def _k_breite_setzen(self, pt: float) -> None:
        """Konturbreite setzen."""
        self.k_wahl.setLinie(Linie(self.k_farbe.farbe or Farbe.SCHWARZ, float(pt), str(self.k_art.currentData() or "einfach")))

    def fuellung_waehlen(self, art: str) -> None:
        """Die Füllungsart wählen („verlauf“, „textur“, „muster“, „bild“ …); die Füllung gilt sofort, die Felder dazu sind bedienbar."""
        radio = {"keine": self.r_keine, "farbe": self.r_farbe, "verlauf": self.r_verlauf, "graduell": self.r_verlauf, "textur": self.r_textur,
                 "muster": self.r_muster, "bild": self.r_bild}.get(art)
        if radio is not None and not radio.isChecked():
            radio.setChecked(True)

    def _neu(self, *_) -> None:
        """Felder nach Änderung nachführen."""
        super()._neu()
        self._felder_zeigen()

    def _felder_zeigen(self) -> None:
        """Nur die Felder zur gewählten Füllungs- und Linienart zeigen (Keine und Automatisch haben keine weiteren Felder)."""
        if not hasattr(self, "g_lin_form"):
            return
        r = self.r_bild.isChecked() or (self.r_bild.isHidden() and self.r_textur.isChecked())      # Panel mit „Bild- oder Texturfüllung“: Struktur und Bild zusammen
        for g, an in ((self.g_farbe, self.r_farbe.isChecked()), (self.g_verlauf, self.r_verlauf.isChecked()), (self.g_textur, self.r_textur.isChecked()),
                      (self.g_muster, self.r_muster.isChecked()), (self.g_bild, r)):
            g.setVisible(an)
        verlauf = getattr(self, "k_verlauf", None) is not None and self.k_verlauf.isChecked()
        self.k_farbe.setVisible(not verlauf); self.g_lin_wahl.setVisible(self.k_linie.isChecked() or verlauf); self.g_lin_verlauf.setVisible(verlauf)
        self.g_lin_form.setVisible(self.k_linie.isChecked() or verlauf)
        for a in (self.a_fuell, self.a_kontur):
            a.updateGeometry()

    def _setze_fuellung(self, w: dict) -> None:
        """Füllung und Kontur in die Felder laden."""
        f, r = w.get("fuell"), w.get("rand")
        art = (f or {}).get("art")
        radios = (self.r_keine, self.r_farbe, self.r_verlauf, self.r_textur, self.r_muster, self.r_bild, self.k_keine, self.k_linie)
        for x in radios:
            x.blockSignals(True)
        self.r_keine.setChecked(f is None); self.r_farbe.setChecked(art == "farbe"); self.r_verlauf.setChecked(art in ("verlauf", "graduell"))
        self.r_textur.setChecked(art == "textur"); self.r_muster.setChecked(art == "muster"); self.r_bild.setChecked(art == "bild")
        self.k_keine.setChecked(not r); self.k_linie.setChecked(bool(r))
        for x in radios:
            x.blockSignals(False)
        if f:
            if art == "farbe":
                self.farbe.setFarbe(f["farbe"])
            elif art in ("verlauf", "graduell"):
                self.v1.setFarbe(f.get("dunkel", f.get("farbe", Farbe.BLAU_DUNKEL))); self.v2.setFarbe(f.get("hell", Farbe.BLAU_HELL))
            elif art == "textur":
                self.textur.setCurrentIndex(max(0, self.textur.findData(f.get("key"))))
            elif art == "muster":
                self.muster.setCurrentIndex(max(0, self.muster.findData(f.get("key")))); self.m_farbe.setFarbe(f.get("farbe", Farbe.TINTE))
        if r:
            self.k_wahl.setLinie(Linie(r.get("farbe", Farbe.SCHWARZ), round(r.get("b", 2.0) * 72 / 96, 2), r.get("art", "einfach")))
        self._felder_zeigen()

    def _werte_fuellung(self) -> tuple[dict, dict]:
        """Füllung und Kontur aus den Feldern."""
        if self.r_keine.isChecked():
            fuell = None
        elif self.r_verlauf.isChecked():
            fuell = {"art": "graduell", "dunkel": self.v1.farbe or Farbe.BLAU_DUNKEL, "hell": self.v2.farbe or Farbe.WEISS, "farbe": self.v1.farbe or Farbe.BLAU_DUNKEL}
        elif self.r_textur.isChecked():
            fuell = {"art": "textur", "key": self.textur.currentData()}
        elif self.r_muster.isChecked():
            fuell = {"art": "muster", "key": self.muster.currentData(), "farbe": self.m_farbe.farbe or Farbe.TINTE, "grund": Farbe.WEISS}
        elif self.r_bild.isChecked():
            fuell = {"art": "bild", "unveraendert": True}                       # das Bild bleibt, wie es ist (der Aufrufer behält es)
        else:
            fuell = {"art": "farbe", "farbe": self.farbe.farbe or Farbe.BLAU}
        rand = None if self.k_keine.isChecked() else {"b": self._k_breite() * 96 / 72, "farbe": self.k_farbe.farbe or Farbe.SCHWARZ,
                                                         "art": self.k_art.currentData() or "einfach"}
        return {"fuell": fuell, "rand": rand}, {}

    # ---- Seite 2: Effekte (dieselben wie beim Text, dazu Weiche Kanten und 3D-Drehung) ------------------------------------------------
    def _seite_effekte(self, w: dict) -> QWidget:
        """Reiter Effekte."""
        seite = super()._seite_effekte(w)
        self.weich_knopf = self._voreinstellungs_knopf()
        self.a_weich = Abschnitt("Weiche Kanten", self.weich_knopf)
        self.w_radius = SchiebeFeld(0, 50, " pt", 0.5, 1)
        self.a_weich.zeile("Größe", self.w_radius)
        seite.layout().insertWidget(3, self.a_weich)                           # nach Schatten, Reflektion, Leuchten
        self._weich_an = False
        self.w_radius.valueChanged.connect(lambda *_: self._weich_einschalten())
        self.weich_knopf.clicked.connect(self._weich_menue)
        # 3D-Drehung (nach dem 3D-Format): Drehung um X, Y, Z, Perspektive, Zurücksetzen
        self.a_dreh = Abschnitt("3D-Drehung")
        self.dr_x, self.dr_y, self.dr_z = (self._schritt_feld(-180, 180, "°", 5, 1) for _ in range(3))
        self.dr_pers = self._schritt_feld(0, 120, "°", 5, 1)
        for t, f in (("X-Drehung", self.dr_x), ("Y-Drehung", self.dr_y), ("Z-Drehung", self.dr_z), ("Perspektive", self.dr_pers)):
            self.a_dreh.zeile(t, f)
        self.dr_boden = self._schritt_feld(0, 100, " pt", 1, 1)
        self.dr_text = UmbruchSchalter("Text nicht drehen")
        self.a_dreh.breit(self.dr_text); self.a_dreh.zeile("Abstand vom Boden", self.dr_boden)
        zr = knopf("standard", "Zurücksetzen", aktion=self._drehung_zuruecksetzen); self.a_dreh.breit(zr)
        self.dr_pers.setValue(45)
        seite.layout().insertWidget(seite.layout().indexOf(self.a_3d) + 1, self.a_dreh)
        for f in (self.dr_x, self.dr_y, self.dr_z, self.dr_pers, self.dr_boden):
            f.valueChanged.connect(lambda *_: self._neu())
        self.dr_text.toggled.connect(lambda *_: self._neu())
        return seite

    def _drehung_zuruecksetzen(self) -> None:
        """3D-Drehung zurücksetzen."""
        for f in (self.dr_x, self.dr_y, self.dr_z):
            f.setValue(0)
        self.dr_pers.setValue(45); self.dr_boden.setValue(0); self.dr_text.setChecked(False)

    def _weich_einschalten(self) -> None:
        """Weiche Kanten einschalten."""
        if not self._weich_an:
            self._weich_an = True; self.weich_knopf.setText("Eigene")
        self._neu()

    @staticmethod
    def weich_symbol(radius: float) -> "QIcon":
        """Das Bildchen der Liste: ein Quadrat, dessen Rand mit der Größe weicher wird."""
        from PySide6.QtGui import QColor, QPainter, QPixmap, QRadialGradient
        pm = QPixmap(28, 28); pm.fill(Qt.transparent)
        p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
        k = min(10.0, radius / 5.0)
        g = QRadialGradient(14, 14, 14 * 1.4)
        g.setColorAt(max(0.0, 0.62 - k / 24), QColor(Farbe.BLAU)); g.setColorAt(min(1.0, 0.62 + k / 24), Qt.transparent)
        p.setPen(Qt.NoPen); p.setBrush(g if radius else QColor(Farbe.BLAU)); p.drawRect(3, 3, 22, 22); p.end()
        return QIcon(pm)

    def _weich_menue(self) -> None:
        """Voreinstellungen als Liste mit Bild und Text: Keine weichen Kanten · 1 · 2,5 · 5 · 10 · 25 · 50 Punkt."""

        def waehle(k: float) -> None:
            """Weiche Kanten wählen."""
            self._weich_an = bool(k)
            self.weich_knopf.setText(f"{k:g} pt" if k else "Keine")
            if k:
                self.w_radius.setValue(float(k))
            self._neu()
        m = MenueListe(self)
        m.eintrag("Keine weichen Kanten", lambda: waehle(0), symbol=self.weich_symbol(0))
        for s in WEICH_STUFEN:
            m.eintrag(f"{s:g} Punkt".replace(".", ","), lambda s=s: waehle(s), symbol=self.weich_symbol(s))
        m.exec(self.weich_knopf.mapToGlobal(self.weich_knopf.rect().bottomLeft()))

    def _setze_effekte(self, w: dict) -> None:
        """Effekte in die Felder laden."""
        super()._setze_effekte(w)
        wk = w.get("weich")
        self._weich_an = bool(wk)
        self.weich_knopf.setText("Keine" if not wk else "Eigene")
        self.w_radius.setValue((wk or {}).get("radius", 6.0))
        dr = w.get("drehung") or {}
        self.dr_x.setValue(dr.get("x", 0.0)); self.dr_y.setValue(dr.get("y", 0.0)); self.dr_z.setValue(dr.get("z", 0.0)); self.dr_pers.setValue(dr.get("persp", 45.0))
        self.dr_boden.setValue(dr.get("boden", 0.0)); self.dr_text.blockSignals(True); self.dr_text.setChecked(bool(dr.get("text_gerade"))); self.dr_text.blockSignals(False)

    def _werte_effekte(self) -> dict:
        """Effekte aus den Feldern."""
        fx = super()._werte_effekte()
        if getattr(self, "_weich_an", False):
            fx["weich"] = {"radius": self.w_radius.value()}
        if any(abs(f.value()) > 0.01 for f in (self.dr_x, self.dr_y, self.dr_z, self.dr_boden)):
            fx["drehung"] = {"x": self.dr_x.value(), "y": self.dr_y.value(), "z": self.dr_z.value(), "persp": self.dr_pers.value(),
                             "text_gerade": self.dr_text.isChecked(), "boden": self.dr_boden.value()}
        return fx
