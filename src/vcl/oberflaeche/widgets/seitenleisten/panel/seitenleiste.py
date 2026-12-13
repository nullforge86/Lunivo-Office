"""Die Schreibhilfe-Seitenleiste: Prüfen, Wellen/Vorhersage/AutoKorr, Funde, „Für wen?“, KI-Knöpfe."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QButtonGroup, QStackedWidget, QWidget

from writer.ueberpruefung.korrektur import VORLESEN, REITER
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, rollflaeche, Werkbank
from writer.anbindung import empfaenger as _empfaenger
from vcl.oberflaeche.widgets.seitenleisten.panel.schreib_panel import FundKarte

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.rahmen import karte_einrichten, karten_luft
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label, kleintext_label
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    BREITE_AKTIONSKNOPF_MIN, BREITE_SEITENLEISTE_PANEL, ABSTAND_MITTEL, ABSTAND_NORMAL, BREITE_SCHREIBHILFE_MAX, BREITE_SCHREIBHILFE_MIN, HOEHE_LISTE_HOCH,
    PADDING_SEITENLEISTE_REITER, RAND_KEIN,
)
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, KartenRaster
from writer.funktionen.seitenbereiche import bereichskatalog
from vcl.oberflaeche.widgets.seitenleisten.bereiche import SeitenleisteBereiche
from vcl.oberflaeche.widgets.seitenleisten.sicherung import SicherungPanel
from vcl.oberflaeche.widgets.seitenleisten.schutz import SchutzPanel
from vcl.oberflaeche.widgets.seitenleisten.uebersetzung import UebersetzungAnsicht
from vcl.oberflaeche.widgets.seitenleisten.xml_struktur import XmlPanel
from vcl.oberflaeche.widgets.seitenleisten.panel.ki_panel import ChatPanel
from vcl.oberflaeche.widgets.dialoge.lesen_hilfe import HilfeWannDialog
from vcl.oberflaeche.widgets.seitenleisten.panel.ki import SchreibhilfeKI
from vcl.oberflaeche.widgets.seitenleisten.panel.funde import SchreibhilfeFunde
from vcl.oberflaeche.widgets.seitenleisten.panel.format import SchreibhilfeFormat
from vcl.oberflaeche.widgets.seitenleisten.panel.unterfunktionen import SchreibhilfeUnterfunktionen
from vcl.oberflaeche.widgets.seitenleisten.umschlag import SeitenleisteUmschlag
def werk_reiter_stil() -> str:
    """Stylesheet beim Aufruf formatiert, damit das Thema gilt."""
    return (('QPushButton { border: none; border-bottom: 3px solid transparent; border-radius: 0; padding: ' f"{PADDING_SEITENLEISTE_REITER}" '; font-weight: bold; color: palette(mid); background: transparent; }QPushButton:checked { color: palette(window-text); border-bottom: 3px solid palette(highlight); }QPushButton:hover { color: palette(window-text); }QPushButton:focus { border-bottom: 3px solid palette(highlight); }'))
LEER = ("Nichts gefunden. Das heißt nicht, dass alles richtig ist — die Schreibhilfe sucht nur die Fehler, "
        "die ein Rechtschreibprüfer nicht finden kann.")
NICHTS_GEFUNDEN = "Nichts gefunden."
NICHTS_GEFUNDEN_HINWEIS = LEER.partition(". ")[2]        # dieselbe Aussage wie ``LEER``: Meldung und Hinweis getrennt gesetzt
NOCH_NICHT = "Noch nicht geprüft."
NOCH_NICHT_HINWEIS = "„Prüfen“ sucht die Fehler, die ein Rechtschreibprüfer nicht finden kann."
class SchreibhilfePanel(SchreibhilfeKI, SchreibhilfeFunde, SchreibhilfeFormat, SchreibhilfeUnterfunktionen, SeitenleisteUmschlag, SeitenleisteBereiche, QWidget):
    """Rechte Seitenleiste mit Schreibhilfe, Chat und Formatpanels."""
    _ollama_gefunden = Signal(list)
    bereich_geaendert = Signal(int)
    anheftung = None                                       # Anheften und Lösen (setzt das Hauptfenster, sobald die Randleiste steht)
    BEREICHSSEITEN = {bereichskatalog.SCHUTZ: SchutzPanel, bereichskatalog.XML: XmlPanel, bereichskatalog.SICHERUNG: SicherungPanel}

    BREITE = BREITE_SEITENLEISTE_PANEL                                   # die Seitenleiste ist immer so breit (innerhalb 300–420); der Inhalt passt sich an, nie umgekehrt

    def sizeHint(self):
        """Bevorzugte Größe."""
        from PySide6.QtCore import QSize
        return QSize(self.BREITE + karten_luft("rechts"), super().sizeHint().height())

    def __init__(self, assistent, parent=None):
        """Baut SchreibhilfePanel auf."""
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)     # Rahmen und Fläche aus dem Thema sichtbar
        self.a = assistent
        self._uebersetzung = None                           # beim ersten Öffnen gebaut
        self.setMinimumWidth(BREITE_SCHREIBHILFE_MIN)
        self.setMaximumWidth(BREITE_SCHREIBHILFE_MAX)
        aussen = _spalte("standard", self)
        karte_einrichten(self, aussen, seite="rechts")      # gemeinsames Aussehen mit den Feldern links (thema.py); mit der Symbolleiste rechts eine Karte
        aussen.setSpacing(0)
        self.stapel = QStackedWidget()
        aussen.addWidget(self.stapel, 1)
        seite0 = QWidget()
        self.stapel.addWidget(seite0)
        w0 = _spalte("kein", seite0)
        # Werkbank: drei Reiter nach dem, was man gerade braucht — Prüfen (die Funde), Lesen, Schreiben; die KI steht im KI-Chat
        leiste = _reihe("leiste")
        self.werk_reiter = QButtonGroup(self)
        self._werk_namen = list(REITER)
        for i, name in enumerate(REITER):
            b = knopf("gross", name, umschaltbar=True, an=(i == 0), hand=True)
            eigenschaft(b, rolle="werkreiter")
            self.werk_reiter.addButton(b, i); leiste.addWidget(b, 1)
        self._werk_leiste = QWidget(); self._werk_leiste.setLayout(leiste); self._werk_leiste.hide()      # die Reiter stehen in der Leiste rechts (Seitenleiste), nicht mehr oben: mehr Platz
        self.werk_stapel = QStackedWidget()
        w0.addWidget(self.werk_stapel, 1)
        self.werk_reiter.idClicked.connect(self.werk_stapel.setCurrentIndex)
        pruef_seite = QWidget()
        self.werk_stapel.addWidget(pruef_seite)
        pl = _spalte("kein", pruef_seite)
        rahmen = PanelRahmen("Schreibhilfe", schliessbar=False, titel_teile=(("Schreib", None), (" | ", "AKZENT"), ("hilfe", None)),
                             knoepfe=(("circle-question-mark", "Welche Hilfe wann? (F6)", self.welche_hilfe),))
        rahmen.knoepfe[0].setAccessibleName("Welche Hilfe wann")
        pl.addWidget(rahmen)
        v = rahmen.inhalt                                                  # Kopfzeile und Abstände aus dem gemeinsamen Baustein
        self.chips = {}                                   # We/Vo/Ko stehen jetzt auf dem Reiter „Schreiben“ — hier bleibt mehr Platz für die Funde
        self._einfuehrung = []
        self.liste = _spalte("standard")
        host = QWidget()
        host.setLayout(self.liste)
        self._leerzustand(NOCH_NICHT, NOCH_NICHT_HINWEIS)
        self.liste.addStretch(1)
        sc = rollflaeche(host)                                                       # nie seitlich rollen müssen: alles auf der Karte bleibt erreichbar
        sc.setMinimumHeight(HOEHE_LISTE_HOCH)                                        # der Hauptinhalt: die Funde bekommen immer Platz, auch auf kleinen Bildschirmen
        self.alle = knopf("standard", "Alle sicheren Fehler ändern", aktion=self._alle)
        self.alle.hide()
        # Oben die Bedienung („Für wen“, „Worum geht's?“, Prüfen · KI-Korrektur · Vorschläge), darunter der Ergebnisbereich; getrennt durch Abstand, nicht durch Linien
        # Eine Zeile statt zwei Reihen Chips: „Für wen?“ als Auswahl, daneben „Worum geht's?“ — der Platz gehört den Funden
        kontext = QWidget(); kontext_gitter = FormularGitter(kontext); kontext_gitter.setContentsMargins(*RAND_KEIN)
        fw = kleintext_label("Für wen")
        self.thema = Auswahlfeld()
        for name in _empfaenger():
            self.thema.addItem(name)
        self.thema.setCurrentText(self.a.thema)
        self.thema.an_inhalt()
        self.thema.setToolTip("Für wen schreiben Sie? Danach richtet sich, was als Fehler zählt und welche Wörter vorgeschlagen werden.")
        self.thema.setAccessibleName("Für wen")
        self.thema.currentTextChanged.connect(self.a.setze_thema)
        self.worum = zeilenfeld("frei", platzhalter="Worum geht's? (freiwillig)", name="Worum geht es im Text (freiwillig)")
        self.worum.setMaxLength(300)
        eigenschaft(self.worum, rolle="worum")
        pal = self.worum.palette(); pal.setColor(QPalette.PlaceholderText, QColor(Farbe.WARNUNG)); self.worum.setPalette(pal)
        fw2 = kleintext_label("Worum geht's?")
        kontext_gitter.reihe((fw, self.thema), (fw2, self.worum), gewichte=(2, 3))
        v.addWidget(kontext)
        # Unten, wo man nach dem Schreiben hinschaut: „Prüfen“ mit seiner Erklärung, darunter die beiden KI-Wege
        zk = KartenRaster(min_breite=BREITE_AKTIONSKNOPF_MIN, abstand=ABSTAND_NORMAL)  # Raster: Prüfen · KI-Korrektur · Vorschläge gleich breit und gleich hoch
        self.pruefen = knopf("standard", "Prüfen", name="Prüfen", aktion=lambda: self.a.pruefen(True),
                             tooltip="Prüfen (F7) — sucht die Fehler, die ein Rechtschreibprüfer nicht finden kann")
        self.ki_korrektur = knopf("standard", "KI-Korrektur", name="KI-Korrektur", tooltip="KI-Korrektur (F8)")
        self.ki_vorschlaege = knopf("standard", "Vorschläge", name="Vorschläge", tooltip="Verbesserungsvorschläge")
        for b_ in (self.pruefen, self.ki_korrektur, self.ki_vorschlaege):
            b_.setMinimumWidth(b_.sizeHint().width())                    # Beschriftung nie abschneiden: Zelle mindestens so breit wie der Text samt Rand
            zk.addWidget(b_)
        v.addLayout(zk)
        v.addWidget(sc, 1)
        v.addWidget(self.alle)
        self.ki_info = hinweis_label("")                                 # steht über dem KI-Chat, solange Ollama gefunden, aber kein Modell verbunden ist
        self._ki_fn = None
        self.ki_aktion = knopf("standard", aktion=lambda: self._ki_fn() if self._ki_fn else None)
        self.a.fundeGeaendert.connect(self.zeige)
        self.a.schalterGeaendert.connect(self._schalter_nachziehen)
        self.a.themaGeaendert.connect(self._thema_nachziehen)
        self._ollama_gefunden.connect(self._ollama_da)
        self._seite_ki = rollflaeche()                                              # der Chat passt sich der Breite an, nichts wird seitlich abgeschnitten
        self._ki_seiten = QStackedWidget()                                          # der KI-Bereich: der Chat, darüber bei Bedarf die Übersetzung
        self._ki_seiten.addWidget(self._seite_ki)
        self.stapel.addWidget(self._ki_seiten)

    # ---- Werkbank --------------------------------------------------------------------------------
    def _werk_bauen(self) -> None:
        """Die Reiter Lesen und Schreiben aus dem Katalog; der Reiter Prüfen sind die Funde plus die Wege dahin. Der Hinweis auf ein gefundenes
        Ollama (``ki_banner``) steht im KI-Chat."""
        self.ki_banner = QWidget()
        bl = _spalte("standard", self.ki_banner)
        bl.addWidget(self.ki_info); bl.addWidget(self.ki_aktion)
        self.werk = {}
        for name in self._werk_namen[1:]:
            self.werk[name] = Werkbank(self.fenster, name, ohne=VORLESEN if name == "Lesen" else None)
            seite = PanelRahmen(name, schliessbar=False)                 # Kopfzeile wie bei „Schreibhilfe“ und den Feldern links
            seite.inhalt.addWidget(self.werk[name], 1)
            self.werk_stapel.addWidget(seite)
        self.a.schalterGeaendert.connect(lambda *_: self.werkbank_aktualisieren())

    def werkbank_aktualisieren(self) -> None:
        """Werkbankseiten nachführen."""
        for w in getattr(self, "werk", {}).values():
            w.aktualisieren()

    @property
    def aktueller_reiter(self) -> str:
        """Name des gezeigten Reiters."""
        return self._werk_namen[self.werk_stapel.currentIndex()]

    def zeige_reiter(self, name: str) -> None:
        """Einen Reiter der Werkbank öffnen (und die Seitenleiste auf die Schreibhilfe stellen)."""
        i = self._werk_namen.index(name)
        self.werk_reiter.button(i).setChecked(True)
        self.werk_stapel.setCurrentIndex(i)
        self.zeige_bereich(0)

    # ---- Übersetzung (im KI-Bereich, über dem Chat) -------------------------------------------------
    def uebersetzung_zeigen(self) -> None:
        """Übersetzung anzeigen."""
        if self._uebersetzung is None:
            self._uebersetzung = UebersetzungAnsicht(self.fenster, lambda: self._ki_seiten.setCurrentIndex(0))
            self._ki_seiten.addWidget(self._uebersetzung)
        if self.isHidden():
            self.fenster.toggle_sidebar()
        self._ki_seiten.setCurrentWidget(self._uebersetzung)
        self.zeige_bereich(1)
        self._uebersetzung.oeffnen()

    def bereich_nachziehen(self) -> None:
        """Gezeigten Bereich nachführen."""
        super().bereich_nachziehen()
        if self._uebersetzung is not None and self._uebersetzung.isVisible():
            self._uebersetzung.nachziehen()

    def zeige_bereich(self, i: int) -> None:
        """0 = Schreibhilfe, 1 = KI-Chat."""
        self.stapel.setCurrentIndex(i)
        self.bereich_geaendert.emit(i)

    def setze_bereiche(self) -> None:
        """Den KI-Bereich bauen: der Chat (Hinweis auf ein gefundenes Ollama, Schnellknöpfe, Verlauf, Eingabe) — alles andere steht im Reiter
        Schreibhilfe und im Fenster „KI-Einstellungen“."""
        host = QWidget()
        lay = _spalte("standard", host)                      # Kopf und Ränder bringt der Rahmen des Chats mit
        lay.setSpacing(ABSTAND_MITTEL)
        self.chat = ChatPanel(self.ki, self.fenster, oben=getattr(self, "ki_banner", None))
        self.chat.zurueck.connect(lambda: self.zeige_bereich(0))
        lay.addWidget(self.chat, 1)
        self._seite_ki.setWidget(host)

    def zeige(self, funde: list) -> None:
        """Funde anzeigen."""
        while self.liste.count() > 1:
            it = self.liste.takeAt(0)
            w_ = it.widget()                                  # einmal holen: nach setParent(None) kennt der Eintrag sein Widget nicht mehr
            if w_ is not None:
                w_.hide()
                w_.setParent(None)
                w_.deleteLater()
        if not funde:
            geprueft = self.a._geprueft_rev >= 0
            self._leerzustand(NICHTS_GEFUNDEN if geprueft else NOCH_NICHT, NICHTS_GEFUNDEN_HINWEIS if geprueft else NOCH_NICHT_HINWEIS)
        for i, f in enumerate(funde):
            self.liste.insertWidget(i, FundKarte(f, self.a, dienst=getattr(self, "ki", None)))
        self.alle.setVisible(any(f.art == "fehler" and f.neu for f in funde))
        for w in self._einfuehrung:                                 # mit Funden steht die Liste ganz oben, wie in der ersten Fassung
            w.setVisible(not funde)

    def _alle(self):
        """Alle Korrekturen übernehmen."""
        n = self.a.alle_aendern()
        self.a.status.emit(f"{n} Korrektur(en) übernommen.")

    def welche_hilfe(self):
        """Erklärung der Schreibhilfen öffnen."""
        HilfeWannDialog(self.fenster).exec()
