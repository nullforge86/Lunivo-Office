"""Die Schreibhilfe-Seitenleiste: Prüfen, Wellen/Vorhersage/AutoKorr, Funde, „Für wen?“, KI-Knöpfe."""
from __future__ import annotations

from vcl.qt.widgets.bausteine.farben import eigenschaft

from vcl.qt.widgets.bausteine.zustaende.geruest import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QButtonGroup, QStackedWidget, QWidget

from writer.ueberpruefung.korrektur import VORLESEN, REITER
from vcl.qt.widgets.bausteine.zustaende.geruest import PanelRahmen, rollflaeche, Werkbank
from writer.anbindung import empfaenger as _empfaenger
from vcl.qt.widgets.seitenleisten.panel.schreib_panel import FundKarte
import vcl.qt.widgets.bausteine.symbole.bauteile as symbole

from vcl.qt.widgets.bausteine.farben import Farbe
from vcl.qt.widgets.bausteine.farben.thema import karte_einrichten, karten_luft
from vcl.qt.widgets.bausteine.schrift import hinweis_label, kleintext_label
from vcl.qt.widgets.bausteine.abstaende import (
    BREITE_AKTIONSKNOPF_MIN, BREITE_SEITENLEISTE_PANEL, ABSTAND_MITTEL, ABSTAND_NORMAL, BREITE_SCHREIBHILFE_MAX, BREITE_SCHREIBHILFE_MIN, HOEHE_LISTE_HOCH,
    ICON_NORMAL, PADDING_SEITENLEISTE_REITER, RAND_KEIN,
)
from vcl.qt.widgets.menues.dropdown import Auswahlfeld, MenueListe
from vcl.qt.widgets.bausteine.interaktion.feld import zeilenfeld
from vcl.qt.widgets.bausteine.interaktion.knopf import knopf_knopf as knopf
from vcl.qt.widgets.bausteine.zustaende.geruest import FormularGitter, KartenRaster
from writer.anbindung import sicherungs_ordner
from vcl.qt.widgets.seitenleisten.panel.ki_panel import ChatPanel
from vcl.qt.widgets.dialoge.lesen_hilfe import HilfeWannDialog
from vcl.qt.widgets.seitenleisten.panel.schreib_ki import SchreibhilfeKI
from vcl.qt.widgets.seitenleisten.panel.schreib_funde import SchreibhilfeFunde
from vcl.qt.widgets.seitenleisten.panel.schreib_format import SchreibhilfeFormat
from vcl.qt.widgets.seitenleisten.panel.schreib_unterfunktionen import SchreibhilfeUnterfunktionen
def werk_reiter_stil() -> str:
    """Stylesheet beim Aufruf formatiert, damit das Thema gilt."""
    return (('QPushButton { border: none; border-bottom: 3px solid transparent; border-radius: 0; padding: ' f"{PADDING_SEITENLEISTE_REITER}" '; font-weight: bold; color: palette(mid); background: transparent; }QPushButton:checked { color: palette(window-text); border-bottom: 3px solid palette(highlight); }QPushButton:hover { color: palette(window-text); }QPushButton:focus { border-bottom: 3px solid palette(highlight); }'))
LEER = ("Nichts gefunden. Das heißt nicht, dass alles richtig ist — die Schreibhilfe sucht nur die Fehler, "
        "die ein Rechtschreibprüfer nicht finden kann.")
NICHTS_GEFUNDEN = "Nichts gefunden."
NICHTS_GEFUNDEN_HINWEIS = LEER.partition(". ")[2]        # dieselbe Aussage wie ``LEER``: Meldung und Hinweis getrennt gesetzt
NOCH_NICHT = "Noch nicht geprüft."
NOCH_NICHT_HINWEIS = "„Prüfen“ sucht die Fehler, die ein Rechtschreibprüfer nicht finden kann."
class SchreibhilfePanel(SchreibhilfeKI, SchreibhilfeFunde, SchreibhilfeFormat, SchreibhilfeUnterfunktionen, QWidget):
    _ollama_gefunden = Signal(list)
    bereich_geaendert = Signal(int)

    BREITE = BREITE_SEITENLEISTE_PANEL                                   # die Seitenleiste ist immer so breit (innerhalb 300–420); der Inhalt passt sich an, nie umgekehrt

    def sizeHint(self):
        from PySide6.QtCore import QSize
        return QSize(self.BREITE + karten_luft("rechts"), super().sizeHint().height())

    def __init__(self, assistent, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)     # Rahmen und Fläche aus dem Thema (Mint) sichtbar
        self.a = assistent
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
        # Werkbank: vier Reiter nach dem, was man gerade braucht — Prüfen (die Funde), Lesen, Schreiben, KI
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
        self.ki_info = hinweis_label("")                                 # steht auf dem Reiter KI, solange kein Modell verbunden ist
        self._ki_fn = None
        self.ki_aktion = knopf("standard", aktion=lambda: self._ki_fn() if self._ki_fn else None)
        self.a.fundeGeaendert.connect(self.zeige)
        self.a.schalterGeaendert.connect(self._schalter_nachziehen)
        self.a.themaGeaendert.connect(self._thema_nachziehen)
        self._ollama_gefunden.connect(self._ollama_da)
        self._seite_ki = rollflaeche()                                              # der Chat passt sich der Breite an, nichts wird seitlich abgeschnitten
        self.stapel.addWidget(self._seite_ki)

    # ---- Werkbank --------------------------------------------------------------------------------
    def _werk_bauen(self) -> None:
        """Die Reiter Lesen, Schreiben und KI aus dem Katalog; der Reiter Prüfen sind die Funde plus die Wege dahin."""
        self.ki_banner = QWidget()
        bl = _spalte("standard", self.ki_banner)
        bl.addWidget(self.ki_info); bl.addWidget(self.ki_aktion)
        self.werk = {}
        for name in self._werk_namen[1:]:
            self.werk[name] = Werkbank(self.fenster, name, self.ki_banner if name == "KI" else None, ohne=VORLESEN if name == "Lesen" else None)
            seite = PanelRahmen(name, schliessbar=False)                 # Kopfzeile wie bei „Schreibhilfe“ und den Feldern links
            seite.inhalt.addWidget(self.werk[name], 1)
            self.werk_stapel.addWidget(seite)
        self.a.schalterGeaendert.connect(lambda *_: self.werkbank_aktualisieren())

    def werkbank_aktualisieren(self) -> None:
        for w in getattr(self, "werk", {}).values():
            w.aktualisieren()

    @property
    def aktueller_reiter(self) -> str:
        return self._werk_namen[self.werk_stapel.currentIndex()]

    def zeige_reiter(self, name: str) -> None:
        """Einen Reiter der Werkbank öffnen (und die Seitenleiste auf die Schreibhilfe stellen)."""
        i = self._werk_namen.index(name)
        self.werk_reiter.button(i).setChecked(True)
        self.werk_stapel.setCurrentIndex(i)
        self.zeige_bereich(0)

    def _bereiche_menue(self, eltern, menue_text: str):
        """Das Menü am Titel „Formatierung ▾“: die Bereiche der Seitenleiste wie in der Vorlage (der eigene Bereich trägt den Haken)."""
        m = MenueListe(eltern)
        tun = lambda name: (lambda: self.fenster.befehle.tun(name))
        m.eintrag("Formatvorlagen und Formatierung", tun("formatvorlagenBereich"), symbol=symbole.symbolbild("pen-line", ICON_NORMAL))
        m.eintrag("Auswahlbereich", tun("auswahlbereich"), symbol=symbole.symbolbild("mouse-pointer", ICON_NORMAL))
        m.eintrag("Bearbeitung einschränken", tun("bearbeitungEinschraenken"), symbol=symbole.symbolbild("lock", ICON_NORMAL))
        m.eintrag("Formatierung", None, symbol=symbole.symbolbild("sliders-horizontal", ICON_NORMAL), haken=True)
        m.eintrag("Sicherungsverwaltung", self._sicherungen_zeigen, symbol=symbole.symbolbild("rotate-ccw", ICON_NORMAL))
        return m

    @staticmethod
    def _sicherungen_zeigen() -> None:
        """Der Ordner mit den Sicherungskopien (derselbe wie in den Optionen)."""
        import os
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        ordner = sicherungs_ordner()
        os.makedirs(ordner, exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(ordner))

    def zeige_bereich(self, i: int) -> None:
        """0 = Schreibhilfe, 1 = KI-Chat."""
        self.stapel.setCurrentIndex(i)
        self.bereich_geaendert.emit(i)

    def setze_bereiche(self) -> None:
        """Den KI-Bereich bauen: nur der Chat (Verlauf, Eingabe) — alles andere steht im Reiter Schreibhilfe und im Fenster „KI-Einstellungen“."""
        host = QWidget()
        lay = _spalte("standard", host)                      # Kopf und Ränder bringt der Rahmen des Chats mit
        lay.setSpacing(ABSTAND_MITTEL)
        self.chat = ChatPanel(self.ki, self.fenster)
        self.chat.zurueck.connect(lambda: self.zeige_bereich(0))
        lay.addWidget(self.chat, 1)
        self._seite_ki.setWidget(host)

    def zeige(self, funde: list) -> None:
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
        n = self.a.alle_aendern()
        self.a.status.emit(f"{n} Korrektur(en) übernommen.")

    def welche_hilfe(self):
        HilfeWannDialog(self.fenster).exec()
