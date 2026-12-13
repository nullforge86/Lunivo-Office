"""Navigation panel: aus ``vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import QTimer, Qt, Signal
from PySide6.QtWidgets import QListWidget, QStackedWidget, QWidget
from writer.ueberpruefung.korrektur import VORLESEN
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, rollflaeche, Werkbank
from vcl.oberflaeche.widgets.bausteine.rahmen import karte_einrichten
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_SEITENLEISTE_PANEL
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_hilfen import SEITEN
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import NAVIGATION, REITER, TITEL
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suche import NavigationSuche
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.kommentare import NavigationKommentare
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.ueberschriften import NavigationUeberschriften
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.aenderungen import NavigationAenderungen
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.abschnitte import NavigationAbschnitte
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.lesezeichen import NavigationLesezeichen
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_PANELKNOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe
from vcl.oberflaeche.widgets.seitenleisten.panel import SchreibhilfeUnterfunktionen


class NavigationPanel(NavigationSuche, NavigationKommentare, NavigationUeberschriften, NavigationAbschnitte, NavigationLesezeichen, NavigationAenderungen,
                      SchreibhilfeUnterfunktionen, QWidget):
    """Seitenleiste mit Suche, Kommentaren, Überschriften, Abschnitten, Lesezeichen und Änderungen. Fenster (Stimme und Tempo, Format der Suche …) zeigt sie
    als Seite nach denselben Regeln wie die rechte Seitenleiste: eines zur Zeit, und es steht vorn (``SchreibhilfeUnterfunktionen``)."""
    zustandGeaendert = Signal()                  # sichtbar/unsichtbar oder anderes Feld — die Leiste links zeigt es an
    bereich_geaendert = Signal(int)              # eine andere Seite steht vorn (auch ein Fenster)

    def __init__(self, get_editor, fenster=None):
        """Baut NavigationPanel auf."""
        super().__init__()
        self.get_editor, self.fenster = get_editor, fenster
        self.settings = getattr(fenster, "settings", None)
        self.aktion = None                                                  # Rückruf (name, daten) → Hauptfenster
        self.zuletzt = "kommentare"
        self.zuletzt_navigation = NAVIGATION[0]                              # das Feld, das der Knopf „Navigation“ öffnet: das zuletzt gezeigte der drei
        self.sortierung = "neu"
        self.anzeige = "alle"
        self._bearbeite = None                                               # Kennung des Kommentars, der gerade bearbeitet wird
        self.liste: dict[str, QListWidget] = {}
        self.setAttribute(Qt.WA_StyledBackground, True)                      # Seitenfläche hebt sich von der Arbeitsfläche ab
        v = _spalte("standard", self); karte_einrichten(self, v, breite=BREITE_SEITENLEISTE_PANEL, seite="links")      # gemeinsames Aussehen mit dem Schreibhilfe-Panel (thema.py)
        self.stapel = QStackedWidget(); v.addWidget(self.stapel)
        self._seiten: dict[str, PanelRahmen] = {}
        for key in SEITEN:
            r = getattr(self, "_bau_" + key)()
            r.schliessen.connect(self.hide)
            self._seiten[key] = r
            self.stapel.addWidget(r)
        self._t = QTimer(self); self._t.setSingleShot(True); self._t.setInterval(300); self._t.timeout.connect(self.aktualisieren)
        self.bereich_geaendert.connect(lambda _i: self.zustandGeaendert.emit())

    # ---- Steuerung ---------------------------------------------------------------------------------------------
    def zeige_tab(self, key: str) -> None:
        """Seite anzeigen."""
        if key not in SEITEN:
            return
        self.zuletzt = key
        if key in NAVIGATION:
            self.zuletzt_navigation = key
        self.stapel.setCurrentWidget(self._seiten[key])
        self.aktualisieren()
        self.zustandGeaendert.emit()

    def _reiterzeile(self, eigen: str) -> QWidget:
        """Kopf der Felder Inhalt, Abschnitte und Lesezeichen wie in der Vorlage: ein Reiter je Feld, der des Feldes ``eigen`` unterstrichen."""
        zeile = QWidget(); h = _reihe("kein", zeile)
        for key, sym in REITER:
            b = werkzeugknopf("fest", symbol=sym, groesse=GROESSE_PANELKNOPF, tooltip=TITEL[key], name=TITEL[key], umschaltbar=True, an=key == eigen,
                              rolle="abschnittsknopf")
            b.clicked.connect(lambda _=False, k=key, b=b: (b.setChecked(k == eigen), self.zeige_tab(k)))
            h.addWidget(b)
        h.addStretch(1)
        return zeile

    @property
    def aktuelle_seite(self) -> str:
        """Schlüssel der gezeigten Seite."""
        return next((k for k, r in self._seiten.items() if r is self.stapel.currentWidget()), "")

    def showEvent(self, e) -> None:
        """Bereitet den Inhalt beim Anzeigen vor."""
        super().showEvent(e)
        self.aktualisieren()                                             # Kommentare, die bei geschlossenem Feld entstanden, sofort zeigen
        self.zustandGeaendert.emit()

    def hideEvent(self, e) -> None:
        """Räumt beim Ausblenden auf."""
        super().hideEvent(e)
        ed = self.get_editor()
        if ed is not None:
            ed.suchtreffer_setzen([])                                       # die Suchmarkierung verschwindet mit dem Feld
        self.zustandGeaendert.emit()

    def spaeter(self) -> None:
        """Aktualisierung verzögert anstoßen."""
        if self.isVisible():
            self._t.start()

    def aktualisieren(self) -> None:
        """Gezeigte Seite neu füllen."""
        if self.aktuelle_seite == "suche" and self.suchfeld.text():
            self._zaehlen()
        self._ueberschriften()
        self._abschnitte()
        self._lesezeichen()
        self._kommentare()
        self._aenderungen_und_noten()

    def anzahl(self, key: str) -> int:
        """Wie viele Einträge ein Feld gerade zeigt (für Tests und die Zähler)."""
        return {"kommentare": lambda: len(self._karten), "aenderungen": lambda: len(self._aend_karten),
                "noten": lambda: len(self._noten_karten)}.get(key, lambda: 0)()

    # ---- Änderungen und Noten ------------------------------------------------------------------------------------------
    @staticmethod
    def _kartenfeld(r: PanelRahmen, leer_text: str):
        """Ein Feld mit Karten in einer Rolle (ohne seitliches Rollen) und einem Hinweis für den leeren Zustand. → (Layout, Hinweis)"""
        host = QWidget(); lay = _spalte("inhalt", host); lay.addStretch(1)
        leer = hinweis_label(leer_text)
        lay.insertWidget(0, leer)
        sc = rollflaeche(host)
        r.inhalt.addWidget(sc, 1)
        return lay, leer

    # ---- Vorlesen ------------------------------------------------------------------------------------------------------
    def _bau_vorlesen(self) -> PanelRahmen:
        """Seite Vorlesen aufbauen."""
        r = PanelRahmen(TITEL["vorlesen"])
        if self.fenster is not None:
            wb = Werkbank(self.fenster, "Lesen", nur=VORLESEN)
            r.inhalt.addWidget(wb, 1)
            self.vorlesen_zeilen = wb
        return r
