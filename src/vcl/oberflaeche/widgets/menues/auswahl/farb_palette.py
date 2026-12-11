"""Farb palette: aus ``vcl.oberflaeche.widgets.menues.dropdown.farbpalette`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import anwenden, reihe as _reihe, spalte as _spalte
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPixmap
from PySide6.QtWidgets import QFrame, QLabel, QLayout, QScrollArea, QWidget
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
import vcl.oberflaeche.widgets.bausteine.farben as F
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter
from vcl.oberflaeche.widgets.bausteine.felder import AKTIV as _pipette_aktiv, farbe_vom_bildschirm
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_GRUPPENTITEL_PX, ABSTAND_ENG, ICON_KLEIN, PADDING_PALETTE_TITEL_OBEN
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.menues.auswahl.farbpalette_hilfen import _BildKachel, _Kachel, _VerlaufKachel
from vcl.oberflaeche.widgets.bausteine.felder import FarbenDialog
from vcl.oberflaeche.widgets.bausteine.zustaende import zeige_unter


def weitere_farben_unter(parent, fertig, start=None, titel: str = "Farbe") -> None:
    """Wie ``weitere_farben``, aber als Unterfenster: Liegt ``parent`` in einem ``FensterStapel``, öffnet sich „Farben“ als Seite im selben Fenster;
    ``fertig(farbe)`` läuft nach „OK“ (sonst öffnet sich das Fenster wie bisher)."""
    d = FarbenDialog(parent, start, titel)

    def ok() -> None:
        """Gewählte Farbe übernehmen."""
        c = d.farbe()
        F.zuletzt_merken(c.name())
        fertig(c)
    zeige_unter(parent, d, ok)


class FarbPalette(MenueListe):
    """Popup mit „Keine Farbe“, Themenfarben (Grundfarben + Abstufungen), Standardfarben, zuletzt Benutzten, „Weitere Farben …“."""

    gewaehlt = Signal(object)        # QColor — oder None für „Keine Farbe“
    ueberfahren = Signal(object)     # QColor unter der Maus (für Live-Vorschau)
    verlassen = Signal()
    verlauf_gewaehlt = Signal(object)  # QColor: die Farbe der gewählten „Graduellen Füllung“ (nur mit ``verlauf=True``)
    reihe_gewaehlt = Signal(str)       # Schlüssel einer Kachel aus ``reihen`` (z. B. „muster:pct20“)

    def __init__(self, parent=None, *, keine_text: str | None = "Keine Farbe", start=None, titel: str = "Farbe",
                 zuletzt: bool = True, weitere: bool = True, verlauf: bool = False, verlauf_titel: str = "Graduelle Füllung",
                 weitere_text: str = "Weitere Farben …", automatisch: str | None = None,
                 pipette: bool = True, standard: bool = True, reihen: list[tuple[str, list[tuple[str, QPixmap, str]]]] | None = None,
                 raster: list[list[str]] | None = None, keine_haken: bool | None = None):
        """``raster``: ein eigenes Farbfeld ohne Überschriften statt der Thema- und Standardfarben, darunter eine Trennlinie.
        ``keine_haken``: die erste Zeile (``keine_text``) ist ein Kontrollkästchen mit diesem Zustand."""
        super().__init__(parent)
        self._start, self._titel = start, titel
        wid = QWidget()
        v = _spalte("panel", wid)
        self._keine_haken = None
        self._zeilen: dict[str, QWidget] = {}                  # Knopfzeilen, die im Einheitsmaß paarweise nebeneinander rücken
        self._farbgitter: list[QLayout] = []                  # Farbfelder, die im Einheitsmaß die Breite füllen
        if keine_text and keine_haken is not None:
            self._keine_haken = haken_haken("standard", keine_text, an=keine_haken, aktion=lambda _an: self.waehle(None))
            v.addWidget(self._keine_haken)
        elif keine_text:
            keine = knopf("standard", keine_text, ohne_rand=True); keine.setProperty("listenzeile", True)
            keine.setIcon(self._keine_symbol()); keine.clicked.connect(lambda: self.waehle(None))
            v.addWidget(keine); self._zeilen["keine"] = keine
        if raster:
            v.addLayout(self._raster([list(zeile) for zeile in raster]))
            v.addWidget(trennlinie())
            standard = False
        else:
            v.addWidget(self._titel_zeile("Thema-Farben"))
            v.addLayout(self._raster(F.thema_raster()))
        if standard:
            v.addWidget(self._titel_zeile("Standard-Farben"))
            v.addLayout(self._raster([list(F.STANDARD_FARBEN)]))
        if verlauf: # „Graduelle Füllung“ wie in der Vorlage: dieselben Farben als Verläufe
            v.addWidget(self._titel_zeile(verlauf_titel))
            g = kachel_gitter([_VerlaufKachel(self, farbe) for farbe in F.STANDARD_FARBEN], len(F.STANDARD_FARBEN), abstand=ABSTAND_ENG, oben_links=True)
            v.addLayout(g); self._farbgitter.append(g)
        for titel_reihe, kacheln in (reihen or []):        # weitere Kachelreihen im Stil der Palette: (Titel, [(Schlüssel, Bild, Tipp)])
            v.addWidget(self._titel_zeile(titel_reihe))
            g = kachel_gitter([_BildKachel(self, schl, bild, tipp) for schl, bild, tipp in kacheln], max(1, len(kacheln)), abstand=ABSTAND_ENG, oben_links=True)
            v.addLayout(g); self._farbgitter.append(g)
        letzte = F.zuletzt_laden() if zuletzt else []
        if letzte:
            v.addWidget(self._titel_zeile("Zuletzt benutzt"))
            v.addLayout(self._raster([letzte]))
        if automatisch:                                    # „Automatisch“ mit schwarzem Feld (Vorlage: Füllung)
            auto = knopf("standard", automatisch, ohne_rand=True); auto.setProperty("listenzeile", True)
            pm = QPixmap(14, 14); pm.fill(QColor(Farbe.SCHWARZ)); auto.setIcon(QIcon(pm)); auto.clicked.connect(lambda: self.waehle(QColor(Farbe.SCHWARZ)))
            v.addWidget(auto); self._zeilen["auto"] = auto
        if weitere:
            mehr = knopf("standard", weitere_text, ohne_rand=True); mehr.setProperty("listenzeile", True); mehr.setIcon(symbole.symbolbild("palette", ICON_KLEIN))
            mehr.clicked.connect(self._weitere)
            v.addWidget(mehr); self._zeilen["mehr"] = mehr
            if _pipette_aktiv and pipette:
                pip = knopf("standard", "Pipette", ohne_rand=True); pip.setProperty("listenzeile", True); pip.setIcon(symbole.symbolbild("pipette", ICON_KLEIN))
                pip.clicked.connect(self._pipette)
                v.addWidget(pip); self._zeilen["pipette"] = pip
        self._spalte = v
        self.widget(wid)

    def keine_haken_setzen(self, an: bool) -> None:
        """Den Zustand des Kontrollkästchens (``keine_haken``) nachführen, ohne eine Wahl zu melden."""
        if self._keine_haken is not None:
            self._keine_haken.blockSignals(True)
            self._keine_haken.setChecked(an)
            self._keine_haken.blockSignals(False)

    def zusatz_eintrag(self, text: str, aktion) -> None:
        """Ein weiterer Eintrag unter „Weitere Farben …“ (z. B. „Rahmen und Schattierung …“); schließt die Palette und ruft ``aktion``."""
        k = knopf("standard", text, ohne_rand=True); k.setProperty("listenzeile", True)
        k.clicked.connect(lambda: (self.close(), aktion()))
        self._spalte.addWidget(k)

    @staticmethod
    def _titel_zeile(text: str) -> QLabel:
        """Überschrift in der Palette."""
        l = QLabel(text)
        hinweis_stil(l, zusatz="font-size: " f"{SCHRIFT_GRUPPENTITEL_PX}" "px; padding-top: " f"{PADDING_PALETTE_TITEL_OBEN}" ";")
        return l

    @staticmethod
    def _keine_symbol() -> QIcon:
        """Symbol für „keine Farbe“."""
        return symbole.symbolbild("ban", ICON_KLEIN)

    def _raster(self, zeilen: list[list[str]]) -> QLayout:
        """Farbraster aufbauen."""
        g = kachel_gitter((), 1, abstand=ABSTAND_ENG, oben_links=True)
        for z, zeile in enumerate(zeilen):
            for s, farbe in enumerate(zeile):
                g.addWidget(_Kachel(self, farbe), z, s)
        self._farbgitter.append(g)
        return g

    def einheitsmass(self) -> QSize:
        """Klappe im Dokument mit Einheitsmaß: „Keine Farbe“/„Automatisch“ und „Weitere Farben“/„Pipette“ stehen je nebeneinander, wenn sie
        in die Breite passen; ist die Palette höher als ihr Platz, rollt sie (die Einträge darunter bleiben stehen); die Farbfelder füllen
        die Breite (ihre Höhe bleibt); der Inhalt steht oben."""
        innen = self.einheit_innen()
        m = self._spalte.contentsMargins()
        rollen = QScrollArea()
        rollbalken = rollen.verticalScrollBar().sizeHint().width()
        frei = innen.width() - m.left() - m.right()
        for erste, zweite in (("keine", "auto"), ("mehr", "pipette")):
            self._nebeneinander(self._zeilen.get(erste), self._zeilen.get(zweite), frei - rollbalken)
        rollt = self._spalte.totalMinimumSize().height() > innen.height()
        if rollt:
            frei -= rollbalken
        for g in self._farbgitter:
            n = max(1, g.columnCount())
            breite = (frei - (n - 1) * g.horizontalSpacing()) // n
            for i in range(g.count()):
                w = g.itemAt(i).widget()
                if w is not None:
                    w.setFixedWidth(breite)
        if rollt:
            self._rollbar(rollen)
        self._spalte.addStretch(1)
        return super().einheitsmass()

    def _rollbar(self, rollen: QScrollArea) -> None:
        """Den Inhalt der Palette in die rollende Fläche ``rollen`` legen; sie füllt den Platz der Palette."""
        v = self._spalte
        inhalt = QWidget()
        iv = _spalte("panel", inhalt)
        for it, *_stelle in v.leeren():
            if it.widget() is not None:
                iv.addWidget(it.widget())
            elif it.layout() is not None:
                iv.addLayout(it.layout())
            else:
                iv.addItem(it)
        anwenden(v, "kein")
        rollen.setWidget(inhalt); rollen.setWidgetResizable(True); rollen.setFrameShape(QFrame.NoFrame)
        rollen.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        v.addWidget(rollen)
        self._spalte = iv

    def _nebeneinander(self, a: QWidget | None, b: QWidget | None, frei: int) -> None:
        """Zwei Knopfzeilen gleich breit nebeneinander an die Stelle der ersten, wenn beide zusammen in die Breite ``frei`` passen."""
        if a is None or b is None or a.sizeHint().width() + b.sizeHint().width() + self._spalte.spacing() > frei:
            return
        v = self._spalte
        i = v.indexOf(a)
        v.removeWidget(a); v.removeWidget(b)
        r = _reihe("standard")
        r.addWidget(a, 1); r.addWidget(b, 1)
        v.insertLayout(i, r)

    def waehle(self, farbe: QColor | None) -> None:
        """Farbe übernehmen: merken, melden, Popup schließen."""
        if farbe is not None:
            F.zuletzt_merken(farbe.name())
        self.gewaehlt.emit(farbe)
        self.close()

    def _pipette(self) -> None:
        """„Pipette“: eine Farbe vom Bildschirm aufnehmen."""
        self.close()
        c = farbe_vom_bildschirm(self.parentWidget())
        if c is not None:
            F.zuletzt_merken(c.name())
            self.gewaehlt.emit(c)

    def _weitere(self) -> None:
        """Dialog „Weitere Farben“ öffnen."""
        self.close()
        weitere_farben_unter(self.parentWidget(), self.gewaehlt.emit, self._start, self._titel)
