"""„Suchen und Ersetzen“ in der linken Seitenleiste — aufgebaut wie das Fenster der Vorlage, aber als Feld neben dem Text:
Reiter Suchen, Ersetzen, Gehe zu und „In Dateien“ (die Suche in den Dateien eines Ordners, siehe ``seitenleisten/lokalsuche``). Oben „Suchen nach“
mit der Trefferzahl darunter, im Reiter Ersetzen „Ersetzen durch“; dann „Reduzieren“ (eingeklappt „Erweitern“), „Format“ und „Spezial“; erweitert
„Suchen“ (Richtung) und die Suchoptionen; unten „Lesehervorhebung“ und „Suchen in“ (im Reiter Ersetzen „Ersetzen“ und „Alle ersetzen“),
„Vorherige suchen“ und „Weitersuchen“. Eingabe sucht weiter, Umschalt+Eingabe zurück, Esc schließt.

Unterfenster (Schriftart, Absatz, Tabstopps, Formatvorlage für „Format“) öffnen sich als Seite in derselben linken Leiste — die rechte
Seitenleiste bleibt, wie sie ist. Die Suche selbst steht ohne Oberfläche in ``core/suche/textsuche/suche.py``, die Sprungziele kommen über ``writer.funktionen.bearbeiten`` aus dem Framework.
"""
from __future__ import annotations

from typing import Callable

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QComboBox, QDialog, QLabel, QPushButton, QStackedWidget, QWidget

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft
from vcl.oberflaeche.widgets.bausteine.felder import HAUPT, FlacheReiterLeiste, abstand_unter_reiter
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownTaste, haken_haken as haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld, MenueListe

from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_werte import _format_text
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.gehe_zu import SuchenGeheZu
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.auftrag import SuchenAuftrag
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.ablauf import SuchenAblauf
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.format import SuchenFormat
from vcl.oberflaeche.widgets.seitenleisten.lokalsuche import DateiSuchSeite
from writer.funktionen.lokalsuche import suchwerte

RICHTUNGEN = (("abwaerts", "Abwärts"), ("aufwaerts", "Aufwärts"), ("alles", "Alles"))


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

    def _bau_suchen(self) -> QWidget:
        """Aufbau wie das Fenster der Vorlage, von oben nach unten: „Suchen nach“ (darunter Treffer und Format), im Reiter Ersetzen „Ersetzen
        durch“; „Reduzieren“, „Format“, „Spezial“; erweitert „Suchen“ (Richtung) und die Optionen; unten die Knöpfe zum Suchen und Ersetzen."""
        w = QWidget(); v = _spalte("oben", w)
        g = FormularGitter()
        # 1. Suchen nach, darunter die Treffer und das gesuchte Format
        self.such_combo = self._feld(); self.suchfeld = self.such_combo.lineEdit(); self.suchfeld.setPlaceholderText("Suchbegriff eingeben")
        self.such_combo.setAccessibleName("Suchen nach")
        g.zeile(QLabel("Suche&n nach"), self.such_combo)
        self.treffer = QLabel("Keine Suchergebnisse"); hinweis_stil(self.treffer); self.treffer.setWordWrap(True)
        self.treffer.setAccessibleName("Suchergebnis")
        g.breit(self.treffer)
        self.such_format = QLabel(); self.such_format.setWordWrap(True); g.breit(self.such_format)
        # 2. Ersetzen durch (nur im Reiter Ersetzen)
        self.ersatz_combo = self._feld(); self.ersatzfeld = self.ersatz_combo.lineEdit(); self.ersatzfeld.setPlaceholderText("Ersatztext eingeben")
        self.ersatz_combo.setAccessibleName("Ersetzen durch")
        self.ersatz_titel = QLabel("Ersetzen &durch")
        g.zeile(self.ersatz_titel, self.ersatz_combo)
        self.ersatz_format = QLabel(); self.ersatz_format.setWordWrap(True); g.breit(self.ersatz_format)
        v.addLayout(g)
        # 3. Reduzieren / Erweitern, Format, Spezial
        self.erweitern = knopf("standard", aktion=lambda: self._erweitert_zeigen(not self._erweitert))
        self.format_menue = MenueListe(self); self.format_menue.aboutToShow.connect(self._format_menue_fuellen)
        self.spezial_menue = MenueListe(self); self.spezial_menue.aboutToShow.connect(self._spezial_menue_fuellen)
        self.format_knopf = self._knopf("F&ormat", self.format_menue); self.spezial_knopf = self._knopf("S&pezial", self.spezial_menue)
        self.format_knopf.setToolTip("Nach Schrift, Absatz, Tabstopps, Formatvorlage oder Hervorhebung suchen")
        self.spezial_knopf.setToolTip("Absatzmarke, Tabstopp, Platzhalter und andere Sonderzeichen einfügen")
        z = _reihe("standard")
        for k in (self.erweitern, self.format_knopf, self.spezial_knopf):
            z.addWidget(k)
        z.addStretch(1)
        v.addLayout(z)
        # 4. Erweitert: Suchrichtung und Optionen; reduziert steht nur kurz da, was gilt
        self.optionen = QWidget(); og = FormularGitter(self.optionen); og.kurz_gruppen = False
        self.richtung = Auswahlfeld()
        for k, t in RICHTUNGEN:
            self.richtung.addItem(t, k)
        self.richtung.setCurrentIndex(self.richtung.findData("alles"))
        og.zeile(QLabel("&Suchen"), self.richtung)
        self.gross = haken("standard", "&Groß-/Kleinschreibung beachten"); self.ganz = haken("standard", "&Nur ganzes Wort suchen")
        self.platzhalter = haken("standard", "&Platzhalter verwenden"); self.praefix = haken("standard", "Präfi&x beachten")
        self.suffix = haken("standard", "S&uffix beachten"); self.satzzeichen = haken("standard", "&Interpunktionszeichen ignorieren")
        self.leerzeichen = haken("standard", "&Leerzeichen ignorieren")
        for c in (self.gross, self.ganz, self.platzhalter, self.praefix, self.suffix, self.satzzeichen, self.leerzeichen):   # Reihenfolge der Vorlage
            og.breit(c); c.toggled.connect(lambda _a: (self._optionen_neu(), self.zaehlen()))
        v.addWidget(self.optionen)
        self.optionen_text = QLabel(); self.optionen_text.setWordWrap(True); hinweis_stil(self.optionen_text)
        v.addWidget(self.optionen_text)
        v.addWidget(trennlinie())
        # 5. Unten: Lesehervorhebung und Suchen in (im Reiter Ersetzen: Ersetzen, Alle ersetzen), dann Vorherige suchen und Weitersuchen
        lese = MenueListe(self); lese.aboutToShow.connect(lambda: self._lese_menue_fuellen(lese))
        self.suchen_in = MenueListe(self); self.suchen_in.aboutToShow.connect(self._suchen_in_fuellen)
        self.lese_knopf = self._knopf("&Lesehervorhebung", lese); self.in_knopf = self._knopf("Suchen &in", self.suchen_in)
        self.lese_knopf.setToolTip("Alle Treffer farbig hinterlegen oder die Hervorhebung löschen")
        self.in_knopf.setToolTip("Im ganzen Dokument oder nur in der aktuellen Auswahl suchen")
        self.ersetzen = knopf("standard", "&Ersetzen", aktion=self.ersetzen_eins)
        self.alle_ersetzen = knopf("standard", "&Alle ersetzen", aktion=self.ersetzen_alle)
        links = _reihe("standard")
        for k in (self.lese_knopf, self.in_knopf, self.ersetzen, self.alle_ersetzen):
            links.addWidget(k)
        links.addStretch(1)
        v.addLayout(links)
        self.vorherige = knopf("standard", "Vorherige suchen (&V)", tooltip="Vorherigen Treffer suchen (Umschalt+Eingabe)",
                               aktion=lambda: self.weitersuchen(True))
        self.weiter = knopf("standard", "&Weitersuchen", tooltip="Nächsten Treffer suchen (Eingabe)",
                            aktion=lambda: self.weitersuchen(False))
        eigenschaft(self.weiter, hervorgehoben=True)                      # blau wie in der Vorlage
        rechts = _reihe("standard"); rechts.addStretch(1)
        rechts.addWidget(self.vorherige); rechts.addWidget(self.weiter)
        v.addLayout(rechts)
        v.addStretch(1)
        # Verbindungen
        self.suchfeld.textChanged.connect(lambda _t: (self._optionen_neu(), self.zaehlen()))
        self.ersatzfeld.returnPressed.connect(self.ersetzen_eins)
        for feld, name in ((self.suchfeld, "suchen"), (self.ersatzfeld, "ersetzen")):
            feld.installEventFilter(self); feld.setProperty("such_rolle", name)
        self.richtung.currentIndexChanged.connect(lambda _i: (self._optionen_neu(), self.zaehlen()))
        # Tab-Reihenfolge wie die Leserichtung
        kette = [self.such_combo, self.ersatz_combo, self.erweitern, self.format_knopf, self.spezial_knopf, self.richtung, self.gross, self.ganz,
                 self.platzhalter, self.praefix, self.suffix, self.satzzeichen, self.leerzeichen, self.lese_knopf, self.in_knopf, self.ersetzen,
                 self.alle_ersetzen, self.vorherige, self.weiter]
        for x, y in zip(kette, kette[1:]):
            QWidget.setTabOrder(x, y)
        self._erweitert_zeigen(True)
        return w

    def _erweitert_zeigen(self, offen: bool) -> None:
        """„Reduzieren“ blendet Richtung und Optionen aus (der Knopf heißt dann „Erweitern“), „Erweitern“ wieder ein."""
        self._erweitert = offen
        self.erweitern.setText("&Reduzieren" if offen else "&Erweitern")
        self.erweitern.setIcon(symbole.symbolbild("chevron-up" if offen else "chevron-down", ICON_NORMAL))
        self.optionen.setVisible(offen)
        self._optionen_neu()

    def _lese_menue_fuellen(self, m: MenueListe) -> None:
        """Menü „Lesehervorhebung“ füllen."""
        m.clear()
        m.eintrag("Alles hervorheben", lambda: self._hervorheben(True))
        m.eintrag("Hervorhebung löschen", lambda: self._hervorheben(False), aktiv=self.hervorheben)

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
        for k in (self.ersatz_titel, self.ersatz_combo, self.ersetzen, self.alle_ersetzen):     # im Reiter Ersetzen wie in der Vorlage
            k.setVisible(ersetzen)
        for k in (self.lese_knopf, self.in_knopf):
            k.setVisible(not ersetzen)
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
                teile.append(c.text().replace("&", ""))
        if self.bereich is not None:
            teile.append("Aktuelle Auswahl")
        self.optionen_text.setText("Gilt jetzt: " + ", ".join(teile))
        self.optionen_text.setVisible(not self._erweitert)               # reduziert: kurz, was gilt
        self._format_zeilen_neu()

    def _format_zeilen_neu(self) -> None:
        """Anzeige der Formatangaben erneuern."""
        for feld, label in (("suchen", self.such_format), ("ersetzen", self.ersatz_format)):
            t = _format_text(self.formate[feld])
            label.setText("Format: " + t if t else ""); label.setVisible(bool(t) and (feld == "suchen" or self.reiter.currentIndex() == 1))
        etwas = bool(self.suchfeld.text() or self.formate["suchen"])        # ohne Suchbegriff sind die Knöpfe unten grau wie in der Vorlage
        for k in (self.lese_knopf, self.in_knopf, self.ersetzen, self.alle_ersetzen, self.vorherige, self.weiter):
            k.setEnabled(etwas)

    def _geaendert(self) -> None:
        """Nach Eingabe neu zählen."""
        self._optionen_neu(); self.zaehlen()
