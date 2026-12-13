"""Popups der Schnellleiste am Diagramm und die Klappen der Diagrammtools — ein Baustein, damit Band und Schnellleiste dasselbe zeigen.

``DiagrammPopup(b, art)`` ist ein ``QMenu`` mit Reitern im Kopf:
    ``"elemente"``  Diagrammelement | Schnelllayout — Haken-Liste (``diagrammElementListe`` / ``diagrammElement``), Kacheln (``diagrammSchnelllayout``)
    ``"stile"``     Formatvorlagen | Farben — Stilminiaturen (``diagrammStil``), Farbzeilen (``diagrammFarben``)
    ``"filter"``    Wert | Name — Reihen und Rubriken mit Haken (Name: Umbenennen, ``diagrammNamenSetzen``), „Übernehmen“ (``diagrammFilterSetzen``), „Daten auswählen …“ (``diagrammDatenBearbeiten``)
``diagramm_bereich_feld(b)`` ist das Auswahlfeld „Diagrammbereich“ der Diagrammtools (Liste ``diagrammTeile``, Wahl ``diagrammTeilWaehlen``).
Die Seiten werden bei jedem Öffnen neu gelesen. Gerechnet wird hier nichts; ``b`` ist der Befehlsbaustein.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QButtonGroup, QCheckBox, QComboBox, QFrame, QLabel, QLineEdit, QMenu, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QStackedWidget, QToolButton, QWidget, QWidgetAction,
)
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte_rolle

from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    DIAGRAMMLISTE_ZUGABE_HOCH, HOEHE_DIAGRAMMLISTE_MAX, HOEHE_DIAGRAMMLISTE_MIN, HOEHE_DIAGRAMMSTAPEL_MIN, SPALTEN_DIAGRAMMSTIL,
)
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_KACHEL_ABZUG_FLACH, DROPDOWN_KACHEL_ABZUG_ZEILE
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    ABSTAND_NORMAL, BREITE_BEREICHSLISTE_POPUP, GROESSE_DIAGRAMMSTIL_POPUP, GROESSE_SCHNELLLAYOUT_BILD, GROESSE_SCHNELLLAYOUT_KNOPF, GROESSE_STILKACHEL_RAND,
    HOEHE_POPUP_SEITE, ICON_NORMAL, QWIDGETSIZE_MAX, RAND_BOX, RAND_POPUP_SEITE, RAND_POPUP_UNTERTEXT, SPALTEN_DIAGRAMM_FARBPUNKTE, SPALTEN_SCHNELLLAYOUT_KLAPPE,
)
from vcl.oberflaeche.widgets.bausteine.felder import FarbPunkte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter
from vcl.oberflaeche.widgets.bausteine.zustaende import FELDHOEHE, abschnittsband, reiter_knopf_stil
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.menues.objektmenues.diagramm_sinnbild import diagramm_strichbild
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import daten_lesen
import vcl.oberflaeche.rendering.diagramme as D
from vcl.oberflaeche.widgets.menues.objektmenues.schnelllayouts import SCHNELLLAYOUTS, SCHNELLLAYOUT_ANZEIGE
from vcl.oberflaeche.widgets.menues.objektmenues.bild_diagramm_menues import stil_bild, BAND_STILE, _stilname

KACHEL = 36
BREITE = 340


def _dg(b) -> dict:
    """Diagrammdaten der Auswahl."""
    return (daten_lesen(b.ed, "diagramm") if getattr(b, "ed", None) else None) or {}


def _kopfknopf(text: str, i: int, gruppe: QButtonGroup) -> QToolButton:
    """Reiterknopf im Popup."""
    t = werkzeugknopf("standard", text, umschaltbar=True); t.setMinimumHeight(KACHEL)
    reiter_knopf_stil(t)
    gruppe.addButton(t, i)
    return t


def _linie() -> QFrame:
    """Trennlinie."""
    f = trennlinie()
    return f


def _ueberschrift(text: str) -> QLabel:
    """Abschnittsband."""
    return abschnittsband(text)


# ---- Kacheln -------------------------------------------------------------------------------------------------------------------------
def layout_bild(nr: int, groesse: QSize = QSize(*GROESSE_SCHNELLLAYOUT_BILD)) -> QPixmap:
    """Strichbild eines Schnelllayouts aus dessen Einstellungen (``SCHNELLLAYOUTS[nr]``); gezeichnet vom gemeinsamen Sinnbild-Zeichner."""
    return diagramm_strichbild(SCHNELLLAYOUTS[nr][1], groesse)


def _farbzeile(farben: list[str], gewaehlt: bool, klick) -> QWidget:
    """Wählbare Farbreihe."""
    z = werkzeugknopf("standard", umschaltbar=True, an=gewaehlt); z.setMinimumHeight(KACHEL - DROPDOWN_KACHEL_ABZUG_FLACH)
    z.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
    pm = QPixmap(6 * 46 + 8, 36); pm.fill(Qt.transparent)
    p = QPainter(pm)
    for i, f in enumerate(farben[:6]):
        p.fillRect(QRectF(4 + i * 46, 2, 44, 32), QColor(f))
    p.end()
    z.setIcon(QIcon(pm)); z.setIconSize(pm.size()); z.clicked.connect(klick)
    z.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)                  # Farben am linken Rand der Zeile statt mittig
    z.setProperty("dropdownKachel", "kachel")
    return z


class DiagrammPopup(MenueListe):
    """Ein Popup mit Reitern; ``art``: ``elemente``, ``stile`` oder ``filter``; ``reiter``: der zuerst gezeigte Reiter."""

    SEITEN = {"elemente": ("Diagrammelement", "Schnelllayout"), "stile": ("Formatvorlagen", "Farben"), "filter": ("Wert", "Name")}

    def __init__(self, b, art: str = "elemente", reiter: int = 0, parent=None, einzeln: bool = False):
        """``einzeln``: nur die Seite ``reiter`` ohne Reiterkopf – so öffnet sie ein Knopf des Bandes, der genau für diese Seite steht."""
        super().__init__(parent or getattr(b, "w", None))
        self.b, self.art, self._start = b, art, reiter
        self._wid = QWidget()
        v = _spalte("kein", self._wid)
        kopf = _reihe("popup")
        self.gruppe = QButtonGroup(self); self.gruppe.setExclusive(True)
        for i, t in enumerate(self.SEITEN[art]):
            kopf.addWidget(_kopfknopf(t, i, self.gruppe))
        kopf.addStretch(1)
        linie = _linie()
        v.addLayout(kopf); v.addWidget(linie)
        if einzeln:
            for teil in (*self.gruppe.buttons(), linie):
                teil.hide()
        self.stapel = QStackedWidget(); v.addWidget(self.stapel, 1)
        self._seiten: list[QWidget] = []
        for _ in self.SEITEN[art]:
            host = QWidget(); _spalte_rolle("kein", host)
            self.stapel.addWidget(host); self._seiten.append(host)
        self.gruppe.idClicked.connect(self.waehle)
        self._feld = self.widget(self._wid)
        self.setFixedWidth(BREITE)
        self.aboutToShow.connect(self.neu_lesen)
        self.waehle(reiter)

    def einheitsmass(self) -> QSize:
        """Klappe im Dokument mit Einheitsmaß: die Seiten füllen den Platz unter den Reitern – Zeilen dicht wie in der Vorlage, Listen und
        Formatvorlagen rollen über die ganze Höhe, die Kacheln richten sich nach der Breite."""
        self.setMinimumWidth(0); self.setMaximumWidth(QWIDGETSIZE_MAX)                    # das Maß der Seite gilt nicht mehr
        self.stapel.setMinimumHeight(0); self.stapel.setMaximumHeight(QWIDGETSIZE_MAX)
        innen = super().einheitsmass()
        self._fuellen(self.stapel.currentIndex())
        return innen

    # ---- Reiter -------------------------------------------------------------------------------------------------------------------
    def waehle(self, i: int) -> None:
        """Reiter wählen."""
        self.gruppe.button(i).setChecked(True)
        self.stapel.setCurrentIndex(i)
        self._fuellen(i)

    def neu_lesen(self) -> None:
        """Beim Öffnen: den Reiter zeigen, den der Aufrufer wollte, mit frisch gelesenen Daten."""
        self.waehle(self._start if self.gruppe.checkedId() < 0 else self.stapel.currentIndex())

    def _fuellen(self, i: int) -> None:
        """Seite beim ersten Öffnen füllen."""
        host = self._seiten[i]
        lay = host.layout()
        while lay.count():
            it = lay.takeAt(0)
            if it.widget() is not None:
                it.widget().hide(); it.widget().deleteLater()
        bau = {("elemente", 0): self._seite_elemente, ("elemente", 1): self._seite_schnelllayout, ("stile", 0): self._seite_vorlagen,
               ("stile", 1): self._seite_farben, ("filter", 0): self._seite_filter, ("filter", 1): self._seite_namen}[(self.art, i)]
        neu = bau()
        lay.addWidget(neu, 1)
        neu.show()                                                   # bei offenem Popup zeigt Qt das neue Widget erst später — gemessen würde sonst eine leere Seite
        if self._einheit is None:                                    # Einheitsmaß (Klappe im Dokument): die Seite füllt den festen Platz
            m = lay.contentsMargins()
            self.setFixedWidth(max(BREITE, neu.sizeHint().width() + m.left() + m.right()))       # eine Seite mit breiterem Raster (Formatvorlagen) macht das Popup breiter
            self.stapel.setFixedHeight(max(HOEHE_DIAGRAMMSTAPEL_MIN,neu.sizeHint().height() + m.top() + m.bottom()))
            self._wid.adjustSize()
        if self.isVisible():                                         # ein offenes Menü misst seine Einträge nur nach einer Änderung neu
            self._feld.setVisible(False); self._feld.setVisible(True)
        self.adjustSize()

    # ---- Diagrammelement -----------------------------------------------------------------------------------------------------------------
    def _zeile(self, w: QWidget) -> QWidget:
        """Zeile einer Liste (Haken, Optionsfeld, Kopf): mit Luft wie im Band; im Einheitsmaß dicht wie in der Vorlage."""
        if self._einheit is None:
            w.setMinimumHeight(KACHEL - DROPDOWN_KACHEL_ABZUG_ZEILE)
        return w

    def _seite_elemente(self) -> QWidget:
        """Seite Diagrammelemente."""
        w = QWidget(); v = _spalte("panel" if self._einheit is None else "popup", w)
        for name, text, an in self.b.diagrammElementListe():
            c = self._zeile(haken("standard", text, an=bool(an)))
            c.clicked.connect(lambda _=False, n=name: (self.b.diagrammElement(None, n), self._fuellen(0)))
            v.addWidget(c)
        v.addStretch(1)                                                  # bei festem Maß bleibt die Liste oben
        return w

    def _seite_schnelllayout(self) -> QWidget:
        """Seite Schnelllayout; im Einheitsmaß ``SPALTEN_SCHNELLLAYOUT_KLAPPE`` kleinere Kacheln je Zeile, die die Breite füllen."""
        w = QWidget(); kacheln = []
        knopf_gr, bild_gr = QSize(*GROESSE_SCHNELLLAYOUT_KNOPF), QSize(*GROESSE_SCHNELLLAYOUT_BILD)
        spalten = 3 if self._einheit is None else SPALTEN_SCHNELLLAYOUT_KLAPPE
        if self._einheit is not None:
            links, _oben, rechts, _unten = RAND_BOX
            breite = (self._einheit.width() - links - rechts - (spalten - 1) * ABSTAND_NORMAL) // spalten
            rand = knopf_gr - bild_gr
            knopf_gr = QSize(breite, breite * knopf_gr.height() // knopf_gr.width())
            bild_gr = knopf_gr - rand
        for platz, i in enumerate(SCHNELLLAYOUT_ANZEIGE):                # Reihenfolge wie im Foto der Vorlage; i ist die gespeicherte Layoutnummer
            name = SCHNELLLAYOUTS[i][0]
            k = werkzeugknopf("standard"); k.setIcon(QIcon(layout_bild(i, bild_gr))); k.setIconSize(bild_gr); k.setToolTip(name)
            k.setFixedSize(knopf_gr); k.setAccessibleName(name)
            k.clicked.connect(lambda _=False, i=i: (self.close(), self.b.diagrammSchnelllayout(None, i)))
            kacheln.append(k)
        kachel_gitter(kacheln, spalten, eltern=w, rand=RAND_BOX, abstand=ABSTAND_NORMAL, rest_dehnt=True, oben_links=True)
        return w

    # ---- Formatvorlagen und Farben -----------------------------------------------------------------------------------------------------
    def _seite_vorlagen(self) -> QWidget:
        """Seite Diagrammstile, darunter die Farbschemata als Punkte: ein Punkt färbt die Vorschauen um, ein Klick auf einen Stil setzt den Stil
        und das gewählte Farbschema. Im Einheitsmaß rollen die Stile, die Kacheln füllen die Breite neben dem Rollbalken."""
        r = None if self._einheit is None else QScrollArea()
        STIL_KACHEL = QSize(*GROESSE_DIAGRAMMSTIL_POPUP) if r is None else self._stilkachel_einheit(r.verticalScrollBar().sizeHint().width())
        d = _dg(self.b)
        aktuell = int(d.get("stil", 0) or 0)
        schemen = D.farbschemen_flach()
        akt = [str(f).lower() for f in (d.get("farben") or [])]
        an = next((n for n, (_name, f) in enumerate(schemen) if akt and [x.lower() for x in f[:len(akt)]] == akt), None)
        self._schema = None                                              # erst ein Klick auf einen Punkt ändert die Farben
        inhalt = QWidget(); v = _spalte("popup", inhalt)
        v.addWidget(_ueberschrift("Systemstil"))
        kacheln = []
        for i, s in enumerate(D.stile_liste()):
            k = werkzeugknopf("standard", umschaltbar=True, an=i == aktuell)
            k.setIcon(QIcon(stil_bild(s["nr"], STIL_KACHEL, d.get("farben")))); k.setIconSize(STIL_KACHEL); k.setToolTip(s["name"]); k.setAccessibleName(s["name"])
            k.setFixedSize(STIL_KACHEL + QSize(*GROESSE_STILKACHEL_RAND))
            k.setProperty("dropdownKachel", "stil")
            k.clicked.connect(lambda _=False, n=s["nr"]: self._stil_waehlen(n))
            kacheln.append(k)
        v.addLayout(kachel_gitter(kacheln, SPALTEN_DIAGRAMMSTIL, abstand=ABSTAND_NORMAL, rest_dehnt=True)); v.addStretch(1)
        punkte = FarbPunkte(schemen, an=an, spalten=SPALTEN_DIAGRAMM_FARBPUNKTE, titel="Farben")
        punkte.gewaehlt.connect(lambda n: self._umfaerben(n, kacheln, STIL_KACHEL))
        seite = QWidget(); lay = _spalte("kein", seite)
        if r is None:
            lay.addWidget(inhalt, 1)                                     # drei Kacheln je Zeile wie in der Vorlage: alle Stile passen, nichts rollt
        else:
            r.setWidget(inhalt); r.setWidgetResizable(True); r.setFrameShape(QFrame.NoFrame)
            r.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
            lay.addWidget(r, 1)
        unten = _spalte("popup"); unten.addWidget(punkte)                # die Punkte bleiben unter den rollenden Stilen stehen
        lay.addLayout(unten)
        return seite

    def _umfaerben(self, schema: int, kacheln: list[QToolButton], groesse: QSize) -> None:
        """Die Stilvorschauen im Farbschema ``schema`` zeigen; es gilt für den nächsten Klick auf einen Stil."""
        self._schema = schema
        reihen = D.farbschemen_flach()[schema][1]
        for k, s in zip(kacheln, D.stile_liste()):
            k.setIcon(QIcon(stil_bild(s["nr"], groesse, reihen)))

    def _stil_waehlen(self, nr: int) -> None:
        """Stil ``nr`` setzen, dazu das Farbschema, falls ein Punkt gewählt wurde."""
        self.close()
        self.b.diagrammStil(None, nr)
        if self._schema is not None:
            self.b.diagrammFarben(None, self._schema)

    def _stilkachel_einheit(self, rollbalken: int) -> QSize:
        """Stilkachel im Einheitsmaß: ``SPALTEN_DIAGRAMMSTIL`` Kacheln füllen die Breite der Klappe neben dem Rollbalken genau, das
        Seitenverhältnis bleibt."""
        links, _oben, rechts, _unten = RAND_POPUP_SEITE
        zugabe, _zugabe_hoch = GROESSE_STILKACHEL_RAND
        breite, hoehe = GROESSE_DIAGRAMMSTIL_POPUP
        frei = self._einheit.width() - links - rechts - (SPALTEN_DIAGRAMMSTIL - 1) * ABSTAND_NORMAL - rollbalken
        b = frei // SPALTEN_DIAGRAMMSTIL - zugabe
        return QSize(b, b * hoehe // breite)

    def _seite_farben(self) -> QWidget:
        """Seite Farben."""
        akt = [str(f).lower() for f in (_dg(self.b).get("farben") or [])]
        inhalt = QWidget(); v = _spalte("popup", inhalt)
        nr = 0
        for gruppe, zeilen in D.farbschemen_gruppen():
            v.addWidget(_ueberschrift(gruppe))
            for name, farben in zeilen:
                z = _farbzeile(farben, [f.lower() for f in farben[:len(akt)]] == akt and bool(akt), lambda _=False, n=nr: (self.close(), self.b.diagrammFarben(None, n)))
                z.setToolTip(name); z.setAccessibleName(name)
                v.addWidget(z); nr += 1
        v.addStretch(1)
        r = QScrollArea(); r.setWidget(inhalt); r.setWidgetResizable(True); r.setFrameShape(QFrame.NoFrame)
        r.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        if self._einheit is None:                                        # im Einheitsmaß rollt die Liste über die ganze Höhe
            r.setFixedHeight(HOEHE_POPUP_SEITE)
        return r

    # ---- Filter ---------------------------------------------------------------------------------------------------------------------------
    def _seite_filter(self) -> QWidget:
        """Seite Datenfilter."""
        daten = self.b.diagrammFilterDaten()
        w = QWidget(); v = _spalte("popup", w)
        self._haken: dict[str, list[tuple[str, QCheckBox]]] = {}
        inhalt = QWidget(); iv = _spalte("kein", inhalt)
        for schl, titel in (("reihen", "Reihe"), ("rubriken", "Rubrik")):
            eintraege = daten.get(schl, [])
            kopf = werkzeugknopf("standard", titel, umschaltbar=True, an=True)
            kopf.setArrowType(Qt.DownArrow); kopf.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); self._zeile(kopf)
            kopf.setProperty("akzentSchrift", True); kopf.setProperty("dropdownKopf", True)
            gruppe = QWidget(); gv = _spalte("einzug", gruppe)
            kopf.toggled.connect(lambda an, k=kopf, g=gruppe: (g.setVisible(an), k.setArrowType(Qt.DownArrow if an else Qt.RightArrow),
                                                               self._hoehe() if self._einheit is None else None))
            alle = self._zeile(haken("standard", "(Alle auswählen)")); alle.setTristate(False)
            gv.addWidget(alle)
            boxen = []
            for name, an in eintraege:
                c = self._zeile(haken("standard", name, an=bool(an)))
                gv.addWidget(c); boxen.append((name, c))
            alle.setChecked(all(c.isChecked() for _n, c in boxen) and bool(boxen))
            alle.clicked.connect(lambda an, bx=boxen: [c.setChecked(an) for _n, c in bx])
            for _n, c in boxen:
                c.toggled.connect(lambda _=False, a=alle, bx=boxen: (a.blockSignals(True), a.setChecked(all(x.isChecked() for _m, x in bx)), a.blockSignals(False)))
            self._haken[schl] = boxen
            iv.addWidget(kopf, ausrichtung=Qt.AlignLeft); iv.addWidget(gruppe)      # links: ein Kopf fester Breite würde sonst die ganze Spalte schmal und mittig machen
        iv.addStretch(1)
        r = QScrollArea(); r.setWidget(inhalt); r.setWidgetResizable(True); r.setFrameShape(QFrame.NoFrame)
        r.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self._listenhoehe(r, inhalt)
        v.addWidget(r, 1)
        v.addWidget(_linie())
        fuss = _reihe("popup")
        ok = knopf("standard", " Übernehmen", name="Filter übernehmen"); ok.setIcon(symbole.symbolbild("refresh-cw", ICON_NORMAL)); ok.setFixedHeight(FELDHOEHE)
        ok.clicked.connect(self._uebernehmen)
        mehr = knopf("standard", "Daten auswählen …", ohne_rand=True); mehr.setFixedHeight(FELDHOEHE)
        mehr.setProperty("akzentSchrift", True); mehr.setProperty("dropdownLink", True)
        mehr.clicked.connect(lambda: (self.close(), self.b.diagrammDatenBearbeiten()))
        if self._einheit is None:
            fuss.addWidget(ok); fuss.addStretch(1); fuss.addWidget(mehr)
        else:                                                            # Einheitsmaß: nebeneinander zu breit – der Link steht unter dem Knopf
            fuss.senkrecht_stellen(); fuss.addWidget(ok, ausrichtung=Qt.AlignLeft); fuss.addWidget(mehr, ausrichtung=Qt.AlignLeft)
        v.addLayout(fuss)
        return w

    def _seite_namen(self) -> QWidget:
        """Reiter „Name“: Reihen und Rubriken umbenennen; „Übernehmen“ schreibt über ``diagrammNamenSetzen`` in die Diagrammdaten."""
        daten = self.b.diagrammFilterDaten()
        w = QWidget(); v = _spalte("popup", w)
        self._felder: dict[str, list[tuple[str, QLineEdit]]] = {}
        inhalt = QWidget(); iv = _spalte("eng", inhalt)
        quelle = self.b.diagrammNamenQuelleLesen()
        for schl, titel, (qwert, qtext) in (("reihen", "Reihe", ("zeile1", "Zeile 1")), ("rubriken", "Rubrik", ("spalte_a", "Spalte A"))):
            iv.addWidget(_ueberschrift(titel))
            gr = QButtonGroup(inhalt)
            for wert, text in ((qwert, qtext), ("keine", "(Keine)")):
                rb = self._zeile(option("standard", text)); rb.setAccessibleName(f"{titel}: {text}")
                rb.setChecked(quelle == wert); gr.addButton(rb)
                rb.clicked.connect(lambda _=False, wv=wert: (self.close(), self.b.diagrammNamenQuelle(None, wv)))
                iv.addWidget(rb)
                if wert == qwert and daten.get(schl):
                    sub = QLabel(", ".join(n for n, _a in daten[schl])); sub.setWordWrap(True)
                    sub.setContentsMargins(*RAND_POPUP_UNTERTEXT); hinweis_stil(sub); iv.addWidget(sub)
            felder = []
            for name, _an in daten.get(schl, []):
                e = zeilenfeld("frei", name, name=f"{titel} {name}"); e.setFixedHeight(FELDHOEHE)
                iv.addWidget(e); felder.append((name, e))
            self._felder[schl] = felder
        iv.addStretch(1)
        r = QScrollArea(); r.setWidget(inhalt); r.setWidgetResizable(True); r.setFrameShape(QFrame.NoFrame)
        r.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self._listenhoehe(r, inhalt)
        v.addWidget(r, 1); v.addWidget(_linie())
        fuss = _reihe("popup")
        ok = knopf("standard", " Übernehmen", name="Namen übernehmen"); ok.setIcon(symbole.symbolbild("refresh-cw", ICON_NORMAL)); ok.setFixedHeight(FELDHOEHE)
        ok.clicked.connect(self._namen_uebernehmen)
        fuss.addWidget(ok); fuss.addStretch(1)
        v.addLayout(fuss)
        return w

    def _namen_uebernehmen(self) -> None:
        """Geänderte Namen übernehmen."""
        neu = {schl: [(alt, e.text().strip()) for alt, e in felder] for schl, felder in self._felder.items()}
        self.close()
        self.b.diagrammNamenSetzen(None, neu)

    def _listenhoehe(self, r: QScrollArea, inhalt: QWidget) -> None:
        """Höhe der rollenden Liste nach ihrem Inhalt; im Einheitsmaß füllt sie stattdessen den Platz über dem Fuß."""
        if self._einheit is None:
            r.setFixedHeight(min(HOEHE_DIAGRAMMLISTE_MAX, max(HOEHE_DIAGRAMMLISTE_MIN, inhalt.sizeHint().height() + DIAGRAMMLISTE_ZUGABE_HOCH)))

    def _hoehe(self) -> None:
        """Höhe an die Seite anpassen."""
        self.stapel.setFixedHeight(max(HOEHE_DIAGRAMMSTAPEL_MIN,self._seiten[self.stapel.currentIndex()].sizeHint().height()))
        self._wid.adjustSize(); self.adjustSize()

    def _uebernehmen(self) -> None:
        """Filterauswahl übernehmen."""
        aus = {schl: [n for n, c in boxen if not c.isChecked()] for schl, boxen in self._haken.items()}
        self.close()
        self.b.diagrammFilterSetzen(None, aus)


# ---- Klappen des Bandes und der Schnellleiste ----------------------------------------------------------------------------------------
# Die Schnellleiste am Diagramm zeigt je zwei Seiten hinter Reitern. Im Band hat jede Seite ihren eigenen Knopf: dort öffnet er nur
# seine Seite (``einzeln``), ohne Reiter zur Seite des Nachbarknopfs.
def elemente_popup(b, einzeln: bool = False) -> DiagrammPopup:
    """Popup der Diagrammelemente."""
    return DiagrammPopup(b, "elemente", 0, einzeln=einzeln)


def schnelllayout_popup(b, einzeln: bool = False) -> DiagrammPopup:
    """Popup der Schnelllayouts."""
    return DiagrammPopup(b, "elemente", 1, einzeln=einzeln)


def stile_popup(b, gross: bool = False) -> DiagrammPopup:
    """Klappe der Diagrammstile: die Stile mit den Farbpunkten darunter, ohne Reiter (die Farbschemata als Liste zeigt „Farbe ändern“).
    Neben dem Diagramm kompakt im Einheitsmaß; ``gross``: die Klappe des Bandes mit großen Kacheln (``GROESSE_DIAGRAMMSTIL_POPUP``),
    ``SPALTEN_DIAGRAMMSTIL`` je Zeile, nichts rollt."""
    p = DiagrammPopup(b, "stile", 0, einzeln=True)
    if not gross:
        p.einheitsmass()
    return p


def farben_popup(b, einzeln: bool = False) -> DiagrammPopup:
    """Popup der Farben."""
    return DiagrammPopup(b, "stile", 1, einzeln=einzeln)


def filter_popup(b) -> DiagrammPopup:
    """Popup des Datenfilters."""
    return DiagrammPopup(b, "filter", 0)


# ---- Das Feld „Diagrammbereich“ --------------------------------------------------------------------------------------------------------
def diagramm_bereich_feld(b) -> QWidget:
    """Auswahlfeld „Diagrammbereich“ der Diagrammtools: oben die Liste der Teile (zeigt den gewählten), darunter „Formatieren“ und
    „Formatvorlage zurücksetzen“. ``auffrischen()`` (vom Band bei jeder Änderung gerufen) liest Liste und Auswahl neu."""
    host = QWidget()
    v = _spalte("eng", host)
    cb = Auswahlfeld(); cb.setMaxVisibleItems(16); cb.view().setMinimumWidth(BREITE_BEREICHSLISTE_POPUP)   # schmal im Band, die Liste ganz breit
    cb.setAccessibleName("Diagrammbereich"); cb.setToolTip("Diagrammbereich")
    v.addWidget(cb)
    zeile = _reihe("eng")          # wie in der Vorlage nebeneinander unter dem Feld
    v.addLayout(zeile)
    for text, sym, f in (("Formatieren", "pinsel", lambda: getattr(b.w, "diagrammformat_seitenleiste", lambda: None)()),
                         ("Formatvorlage zurücksetzen", "undo-2", lambda: b.diagrammZuruecksetzen())):
        k = werkzeugknopf("standard"); k.setIcon(symbole.symbolbild(sym, ICON_NORMAL)); k.setIconSize(QSize(ICON_NORMAL, ICON_NORMAL)); k.setText(text);k.setToolTip(text); k.setAccessibleName(text)
        k.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); k.setMinimumHeight(FELDHOEHE)
        k.clicked.connect(lambda _=False, f=f: f())
        zeile.addWidget(k)
    stumm = [False]

    def auffrischen() -> None:
        """Liste der Diagrammbereiche nachführen."""
        if cb.view().isVisible():
            return
        teile = b.diagrammTeile() or []
        aktuell = b.feld_diagrammTeil()
        stumm[0] = True
        cb.clear()
        for schl, name in teile:
            cb.addItem(name, schl)
        i = max(0, cb.findText(aktuell))
        if cb.count():
            cb.setCurrentIndex(i)
        else:
            cb.addItem("Diagrammbereich", "diagrammbereich")
        cb.setEnabled(bool(teile))
        stumm[0] = False

    def gewaehlt(i: int) -> None:
        """Gewählten Bereich markieren."""
        if stumm[0] or i < 0:
            return
        b.diagrammTeilWaehlen(None, cb.itemData(i))
        ed = getattr(b, "ed", None)
        if ed is not None:
            ed.ansicht.update()
        w = getattr(b, "w", None)
        if w is not None and hasattr(w, "diagrammformat_folgen"):
            w.diagrammformat_folgen()
    cb.activated.connect(gewaehlt)
    host.auffrischen = auffrischen
    host.feld = cb
    auffrischen()
    return host


KLAPPEN = {"diagrammSchnelllayout": lambda b: schnelllayout_popup(b, True),
           "diagrammFarben": lambda b: farben_popup(b, True), "diagrammStilKlappe": lambda b: stile_popup(b, True), "diagrammFilter": filter_popup}
FELDER = {"diagrammBereich": diagramm_bereich_feld}


def diagramm_stile_galerie(b) -> dict:
    """Die Galerie im Band: eine Kachel je Stil und das Menü mit allen (Aufbau wie ``form_menues.formstile_galerie``)."""
    kacheln = [(_stilname(i), stil_bild(i), lambda i=i: b.diagrammStil(None, i)) for i in range(BAND_STILE)]      # wie in der Vorlage vier im Band, alle im Popup
    return {"kacheln": kacheln, "menue": stile_popup(b, gross=True), "name": "Diagrammstile"}   # der Pfeil zeigt alle Formatvorlagen groß mit den Farbpunkten
