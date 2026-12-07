"""„Suchen und Ersetzen“ in der linken Seitenleiste — aufgebaut wie das Fenster der Vorlage, aber als Feld neben dem Text:
Reiter Suchen, Ersetzen, Gehe zu und „In Dateien“ (die Suche in den Dateien eines Ordners, siehe ``seitenleisten/lokalsuche``). Oben das Suchfeld mit Pfeilen für vorherigen/nächsten Treffer und der Trefferzahl, im Reiter Ersetzen
das Ersatzfeld mit „Ersetzen“ und „Alle ersetzen“; darunter zwei einklappbare Abschnitte: „Suchoptionen“ (Richtung, Groß/klein …) und
„Weitere Werkzeuge“ (Format, Sonderzeichen, Hervorheben, Suchen in). Eingabe sucht weiter, Umschalt+Eingabe zurück, Esc schließt.

Unterfenster (Schriftart, Absatz, Tabstopps, Formatvorlage für „Format“) öffnen sich als Seite in derselben linken Leiste — die rechte
Seitenleiste bleibt, wie sie ist. Die Suche selbst steht ohne Oberfläche in ``core/suche/textsuche/suche.py``, die Sprungziele kommen über ``writer.funktionen.bearbeiten`` aus dem Framework.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from typing import Callable

from PySide6.QtCore import Qt, Signal
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
from vcl.oberflaeche.widgets.bausteine.felder import HAUPT, FlacheReiterLeiste, abstand_unter_reiter
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from PySide6.QtWidgets import QComboBox, QDialog, QFrame, QLabel, QPushButton, QStackedWidget, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.zustaende import EinklappGruppe
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.abstaende import SUCHEN_KNOPF_ZUGABE
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, HOEHE_SUCHOPTION
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownTaste

from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_werte import KNOPF_H, _format_text
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.gehe_zu import SuchenGeheZu
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.auftrag import SuchenAuftrag
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.ablauf import SuchenAblauf
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.format import SuchenFormat
from vcl.oberflaeche.widgets.seitenleisten.lokalsuche import DateiSuchSeite
from writer.funktionen.lokalsuche import suchwerte

RICHTUNGEN = (("abwaerts", "Abwärts"), ("aufwaerts", "Aufwärts"), ("alles", "Alles"))


def _linie() -> QFrame:
    """Trennlinie."""
    l = trennlinie()
    return l


class SuchenFeld(SuchenGeheZu, SuchenAuftrag, SuchenAblauf, SuchenFormat, QWidget):
    """Inhalt des Feldes „Suchen und ersetzen“. ``unterfenster(dialog) -> bool`` zeigt ein Unterfenster in der linken Leiste (wie ``exec``)."""
    schliessen = Signal()

    def __init__(self, get_editor: Callable, unterfenster: Callable[[QDialog], bool]):
        """Baut SuchenFeld auf."""
        super().__init__()
        self.get_editor, self.unterfenster = get_editor, unterfenster
        self.hervorheben = True                    # Lesehervorhebung: alle Treffer farbig hinterlegt
        self.bereich: tuple[int, int] | None = None # „Suchen in ▸ Aktuelle Auswahl“
        self.formate: dict[str, dict] = {"suchen": {}, "ersetzen": {}}
        self._fokus = "suchen"                    # für welches Feld „Format“ und „Spezial“ gelten
        v = _spalte("inhalt", self)
        self.reiter = FlacheReiterLeiste(HAUPT)                       # dieselbe flache Reiterleiste wie in allen Seitenleisten-Fenstern
        for t in ("Suchen", "Ersetzen", "Gehe zu", suchwerte.REITER):
            self.reiter.addTab(t)
        v.addWidget(self.reiter); abstand_unter_reiter(v, self.reiter)
        self.seiten = QStackedWidget(); v.addWidget(self.seiten, 1)
        self.seiten.addWidget(self._bau_suchen())
        self.seiten.addWidget(self._bau_gehe_zu())
        self.dateisuche = DateiSuchSeite()
        self.seiten.addWidget(self.dateisuche)
        self.reiter.currentChanged.connect(self._reiter)
        self._reiter(0)

    # ---- Aufbau: Suchen und Ersetzen ----------------------------------------------------------------------------------------------
    def _feld(self) -> QComboBox:
        """Editierbares Auswahlfeld mit Verlauf."""
        c = Auswahlfeld(); c.setEditable(True); c.setInsertPolicy(QComboBox.NoInsert)
        c.lineEdit().setClearButtonEnabled(True)
        return c

    def _knopf(self, text: str, menue: MenueListe | None = None) -> QPushButton:
        """Knopf mit Menü."""
        k = DropdownTaste(text)
        if menue is not None:
            k.menue_setzen(menue)
        return k

    def _sprung(self, symbol: str, tipp: str) -> QToolButton:
        """Pfeilknopf neben dem Suchfeld (vorheriger/nächster Treffer) — quadratisch, so hoch wie das Feld."""
        return werkzeugknopf("fest", symbol=symbol, symbolgroesse="gross", tooltip=tipp, name=tipp, flach=False,
                             groesse=(KNOPF_H + SUCHEN_KNOPF_ZUGABE, KNOPF_H + SUCHEN_KNOPF_ZUGABE))

    @staticmethod
    def _titel(text: str, feld: QWidget) -> QLabel:
        """Beschriftung zum Feld."""
        l = QLabel(text); l.setBuddy(feld)
        f = l.font(); f.setBold(True); l.setFont(f)
        return l

    def _bau_suchen(self) -> QWidget:
        """Aufbau von oben nach unten: was man sucht (Feld, Pfeile, Trefferzahl), was man einsetzt (nur Reiter Ersetzen), dann zwei
        einklappbare Abschnitte — „Suchoptionen“ und „Weitere Werkzeuge“ —, damit nicht alle Knöpfe auf einmal dastehen."""
        w = QWidget(); v = _spalte("oben", w)
        # 1. Suchen nach: Feld mit Pfeilen, darunter die Treffer
        self.such_combo = self._feld(); self.suchfeld = self.such_combo.lineEdit(); self.suchfeld.setPlaceholderText("Suchbegriff eingeben")
        self.such_combo.setAccessibleName("Suchen nach")
        v.addWidget(self._titel("Suchen &nach", self.such_combo))
        z = _reihe("eng")
        self.vorherige = self._sprung("trefferHoch", "Vorherigen Treffer suchen (Umschalt+Eingabe)")
        self.weiter = self._sprung("trefferRunter", "Nächsten Treffer suchen (Eingabe)")
        z.addWidget(self.such_combo, 1); z.addWidget(self.vorherige); z.addWidget(self.weiter)
        v.addLayout(z)
        self.treffer = QLabel("Keine Suchergebnisse"); hinweis_stil(self.treffer); self.treffer.setWordWrap(True)
        self.treffer.setAccessibleName("Suchergebnis")
        v.addWidget(self.treffer)
        self.such_format = QLabel(); self.such_format.setWordWrap(True); v.addWidget(self.such_format)
        # 2. Ersetzen durch (nur im Reiter Ersetzen)
        self.ersatz_bereich = QWidget(); ev = _spalte("oben", self.ersatz_bereich)
        self.ersatz_combo = self._feld(); self.ersatzfeld = self.ersatz_combo.lineEdit(); self.ersatzfeld.setPlaceholderText("Ersatztext eingeben")
        self.ersatz_combo.setAccessibleName("Ersetzen durch")
        self.ersatz_titel = self._titel("Ersetzen &durch", self.ersatz_combo)
        ev.addWidget(self.ersatz_titel); ev.addWidget(self.ersatz_combo)
        self.ersatz_format = QLabel(); self.ersatz_format.setWordWrap(True); ev.addWidget(self.ersatz_format)
        self.ersetz_zeile = QWidget(); ez = _reihe("standard", self.ersetz_zeile)
        self.ersetzen = self._knopf("&Ersetzen"); self.alle_ersetzen = self._knopf("&Alle ersetzen")
        ez.addWidget(self.ersetzen, 1); ez.addWidget(self.alle_ersetzen, 1)
        ev.addWidget(self.ersetz_zeile)
        v.addWidget(self.ersatz_bereich)
        v.addWidget(_linie())
        # 3. Suchoptionen (eingeklappt; die Zusammenfassung zeigt, was gerade gilt)
        self.optionen_gruppe = EinklappGruppe("Suchoptionen")
        self.erweitern = self.optionen_gruppe.knopf
        self.optionen_text = QLabel(); self.optionen_text.setWordWrap(True); hinweis_stil(self.optionen_text)
        self.optionen = self.optionen_gruppe.inhalt
        ov = self.optionen_gruppe.innen; ov.setSpacing(ABSTAND_KLEIN)
        rz = _reihe("standard"); self.richtung = Auswahlfeld()
        for k, t in RICHTUNGEN:
            self.richtung.addItem(t, k)
        rl = QLabel("Such&richtung:"); rl.setBuddy(self.richtung)
        rz.addWidget(rl); rz.addWidget(self.richtung, 1); ov.addLayout(rz)
        self.gross = haken("standard", "Groß-/Kleinschreibung beachten"); self.ganz = haken("standard", "Nur ganzes Wort suchen")
        self.platzhalter = haken("standard", "Platzhalter verwenden"); self.praefix = haken("standard", "Präfix beachten"); self.suffix = haken("standard", "Suffix beachten")
        self.satzzeichen = haken("standard", "Interpunktionszeichen ignorieren"); self.leerzeichen = haken("standard", "Leerzeichen ignorieren")
        for c in (self.gross, self.ganz, self.platzhalter, self.praefix, self.suffix, self.satzzeichen, self.leerzeichen):
            c.setMinimumHeight(HOEHE_SUCHOPTION); ov.addWidget(c); c.toggled.connect(lambda _a: (self._optionen_neu(), self.zaehlen()))
        v.addWidget(self.optionen_gruppe)
        v.addWidget(self.optionen_text)
        self.erweitern.toggled.connect(lambda offen: self.optionen_text.setVisible(not offen))   # eingeklappt: kurz, was gilt
        # 4. Weitere Werkzeuge: Format, Spezial, Lesehervorhebung, Suchen in — zwei Reihen zu je zwei Knöpfen
        self.werkzeuge = EinklappGruppe("Weitere Werkzeuge")
        g = FormularGitter()
        self.format_menue = MenueListe(self); self.format_menue.aboutToShow.connect(self._format_menue_fuellen)
        self.spezial_menue = MenueListe(self); self.spezial_menue.aboutToShow.connect(self._spezial_menue_fuellen)
        self.format_knopf = self._knopf("Format", self.format_menue); self.spezial_knopf = self._knopf("Sonderzeichen", self.spezial_menue)
        self.format_knopf.setToolTip("Nach Schrift, Absatz, Tabstopps, Formatvorlage oder Hervorhebung suchen")
        self.spezial_knopf.setToolTip("Absatzmarke, Tabstopp, Platzhalter und andere Sonderzeichen einfügen")
        lese = MenueListe(self)
        lese.eintrag("Alle hervorheben", lambda: self._hervorheben(True))
        lese.eintrag("Hervorhebung löschen", lambda: self._hervorheben(False))
        self.suchen_in = MenueListe(self); self.suchen_in.aboutToShow.connect(self._suchen_in_fuellen)
        self.lese_knopf = self._knopf("Hervorheben", lese); self.in_knopf = self._knopf("Suchen in", self.suchen_in)
        self.lese_knopf.setToolTip("Lesehervorhebung: alle Treffer farbig hinterlegen oder die Hervorhebung löschen")
        self.in_knopf.setToolTip("Im ganzen Dokument oder nur in der aktuellen Auswahl suchen")
        for paar in ((self.format_knopf, self.spezial_knopf), (self.lese_knopf, self.in_knopf)):          # zwei Reihen zu je zwei gleich breiten Knöpfen
            reihe = _reihe("standard")
            for knopf in paar:
                reihe.addWidget(knopf, 1)
            g.breit(reihe)
        self.lese_zeile = self.lese_knopf
        self.werkzeuge.innen.addLayout(g)
        v.addWidget(self.werkzeuge)
        v.addStretch(1)
        # Verbindungen
        self.suchfeld.textChanged.connect(lambda _t: (self._optionen_neu(), self.zaehlen()))
        self.ersatzfeld.returnPressed.connect(self.ersetzen_eins)
        for feld, name in ((self.suchfeld, "suchen"), (self.ersatzfeld, "ersetzen")):
            feld.installEventFilter(self); feld.setProperty("such_rolle", name)
        self.richtung.currentIndexChanged.connect(lambda _i: (self._optionen_neu(), self.zaehlen()))
        self.vorherige.clicked.connect(lambda: self.weitersuchen(True)); self.weiter.clicked.connect(lambda: self.weitersuchen(False))
        self.ersetzen.clicked.connect(self.ersetzen_eins); self.alle_ersetzen.clicked.connect(self.ersetzen_alle)
        # Tab-Reihenfolge wie die Leserichtung: Feld, Pfeile, Ersatzfeld, Ersetzen-Knöpfe, Abschnitte
        kette = [self.such_combo, self.vorherige, self.weiter, self.ersatz_combo, self.ersetzen, self.alle_ersetzen, self.erweitern,
                 self.richtung, self.gross, self.ganz, self.platzhalter, self.praefix, self.suffix, self.satzzeichen, self.leerzeichen,
                 self.werkzeuge.knopf, self.format_knopf, self.spezial_knopf, self.lese_knopf, self.in_knopf]
        for x, y in zip(kette, kette[1:]):
            QWidget.setTabOrder(x, y)
        self._optionen_neu()
        return w

    def eventFilter(self, obj, e) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        if e.type() == e.Type.FocusIn and obj.property("such_rolle"):
            self._fokus = obj.property("such_rolle")
        if e.type() == e.Type.KeyPress and obj is self.suchfeld and e.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.weitersuchen(bool(e.modifiers() & Qt.ShiftModifier))
            return True
        return super().eventFilter(obj, e)

    def keyPressEvent(self, e) -> None:
        """Reagiert auf Tastendrücke."""
        if e.key() == Qt.Key_Escape:                                # Esc schließt das Feld (wie das ✕ oben)
            self.schliessen.emit(); return
        super().keyPressEvent(e)

    # ---- Steuerung ------------------------------------------------------------------------------------------------------------------
    def zeige(self, reiter: str = "Suchen", element: str = "") -> None:
        """Reiter „Suchen“, „Ersetzen“, „Gehe zu“ oder „In Dateien“ zeigen; bei „Gehe zu“ optional das Element (Seite, Abschnitt …) wählen."""
        i = {"Suchen": 0, "Ersetzen": 1, "Gehe zu": 2, suchwerte.REITER: 3}.get(reiter, 0)
        self.reiter.setCurrentIndex(i); self._reiter(i)
        if i == 3:
            self.dateisuche.aktivieren()
        elif i == 2:
            gef = self.elemente.findItems({"Bild": "Grafik"}.get(element, element) or "Seite", Qt.MatchExactly)
            if gef:
                self.elemente.setCurrentItem(gef[0])
            self.eingabe.setFocus(); self.eingabe.selectAll()
        else:
            self.suchfeld.setFocus(); self.suchfeld.selectAll()

    def _reiter(self, i: int) -> None:
        """Zwischen Suchen, Ersetzen und Gehe zu wechseln."""
        self.seiten.setCurrentIndex({2: 1, 3: 2}.get(i, 0))
        ersetzen = i == 1
        self.ersatz_bereich.setVisible(ersetzen)
        self.ersatz_format.setVisible(ersetzen and bool(self.formate["ersetzen"]))
        if not ersetzen and self._fokus == "ersetzen":
            self._fokus = "suchen"

    def _optionen_neu(self) -> None:
        """Optionen je nach Eingabe freigeben."""
        pl = self.platzhalter.isChecked()
        sonder = "^" in self.suchfeld.text()
        self.ganz.setEnabled(not pl and not sonder)
        for c in (self.praefix, self.suffix):
            c.setEnabled(not pl and not sonder)
        for c in (self.satzzeichen, self.leerzeichen):
            c.setEnabled(not pl)
        teile = [self.richtung.currentText()]
        for c in (self.gross, self.ganz, self.platzhalter, self.praefix, self.suffix, self.satzzeichen, self.leerzeichen):
            if c.isChecked() and c.isEnabled():
                teile.append(c.text())
        if self.bereich is not None:
            teile.append("Aktuelle Auswahl")
        self.optionen_text.setText("Gilt jetzt: " + ", ".join(teile))
        self._format_zeilen_neu()

    def _format_zeilen_neu(self) -> None:
        """Anzeige der Formatangaben erneuern."""
        for feld, label in (("suchen", self.such_format), ("ersetzen", self.ersatz_format)):
            t = _format_text(self.formate[feld])
            label.setText("Format: " + t if t else ""); label.setVisible(bool(t) and (feld == "suchen" or self.reiter.currentIndex() == 1))

    def _geaendert(self) -> None:
        """Nach Eingabe neu zählen."""
        self._optionen_neu(); self.zaehlen()
