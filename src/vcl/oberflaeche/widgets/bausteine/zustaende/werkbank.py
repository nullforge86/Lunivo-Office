"""Werkbank: die Funktionen eines Reiters der Schreibhilfe als große, selbsterklärende Zeilen (Symbol, Name, Hinweis, Tastenkürzel, bei Schaltern „an/aus“).

Die Zeilen kommen aus ``writer/ueberpruefung/korrektur/schreibhilfe_katalog.py`` und rufen dieselben Befehle wie das Band. Nichts ist grau ohne Weg weiter: Fehlt etwas (Text, KI), führt der Klick
in das passende Fenster oder erklärt es — die Befehle selbst sorgen dafür."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende.rollen import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QPoint, Qt, Signal
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QScrollArea, QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.zustaende.karten_raster import KartenRaster
from writer.ueberpruefung.korrektur import Funktion, fuer_reiter
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.farben import als_karte
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.interaktion import CHIP_B, CHIP_H, schalter_an_stil, schalter_aus_stil
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, ABSTAND_MITTEL, BREITE_FUNKTIONSSYMBOL, ICON_KLEIN, ICON_MITTEL, RAND_FUNKTIONSZEILE, RAND_KEIN
_an, AUS = schalter_an_stil, schalter_aus_stil()   # alte Namen bleiben


class FunktionsZeile(QFrame):
    """Eine große, anklickbare Zeile; mit Tastatur bedienbar (Tab, Leertaste oder Eingabe) und mit Fokusrahmen."""
    clicked = Signal()

    def __init__(self, f: Funktion, fenster):
        """Baut FunktionsZeile auf."""
        super().__init__()
        self.setObjectName("funktionsZeile")
        self.f, self.fenster = f, fenster
        als_karte(self, "zeile")
        self.setMinimumHeight(0)
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setAccessibleName(f.name)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        h = _reihe("panel", self)
        sym = QLabel(); sym.setFixedWidth(BREITE_FUNKTIONSSYMBOL); sym.setAttribute(Qt.WA_TransparentForMouseEvents)
        if symbole.hat(f.symbol):
            sym.setPixmap(symbole.symbolbild(f.symbol, ICON_MITTEL).pixmap(ICON_MITTEL, ICON_MITTEL))
            sym.setProperty("symbolName", f.symbol); sym.setProperty("symbolPx", 22)       # Farbwechsel: Symbol neu beziehen (icons.alle_neu)
        h.addWidget(sym)
        mitte = _spalte("kein"); mitte.addStretch(1)                 # überschüssige Höhe (gleiche Zeileneinheit) verteilt sich oben und unten, nichts wird gestreckt
        self.titel = QLabel(f.name); ft = self.titel.font(); ft.setBold(True); self.titel.setFont(ft)
        self.untertitel = hinweis_label(f.hinweis, klein=True)
        for w in (self.titel, self.untertitel):
            w.setAttribute(Qt.WA_TransparentForMouseEvents)
        kopf = _reihe("inhalt"); kopf.addWidget(self.titel)                 # Titelzeile: nur der Name, kein Tastenkürzel im Knopf (einheitlich; das Kürzel steht in Kurzinfo und Kürzelübersicht)
        kopf.addStretch(1)
        mitte.addLayout(kopf)
        if f.hinweis:
            mitte.addWidget(self.untertitel)
        mitte.addStretch(1)
        h.addLayout(mitte, 1)
        self.zustand = QLabel(); self.zustand.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.zustand.setAlignment(Qt.AlignCenter); self.zustand.setFixedSize(CHIP_B, CHIP_H)      # „an“ und „aus“ gleich groß, nicht auf den Text gequetscht
        if f.art == "schalter":
            h.addWidget(self.zustand, 0, Qt.AlignVCenter)                  # Chip so hoch wie sein Text, nicht auf die Kartenhöhe gezogen
        elif f.art == "menue":
            pf = QLabel(); pf.setPixmap(symbole.symbolbild("chevron-down", ICON_KLEIN).pixmap(ICON_KLEIN, ICON_KLEIN)); pf.setAttribute(Qt.WA_TransparentForMouseEvents); h.addWidget(pf, 0, Qt.AlignVCenter)
        self.setToolTip(f.hinweis or f.name)
        self.clicked.connect(self._los)
        self.aktualisieren()

    def mouseReleaseEvent(self, e) -> None:
        """Reagiert auf das Loslassen einer Maustaste."""
        if e.button() == Qt.LeftButton and self.rect().contains(e.position().toPoint()):
            self.clicked.emit()

    def keyPressEvent(self, e) -> None:
        """Reagiert auf Tastendrücke."""
        if e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space):
            self.clicked.emit()
        else:
            super().keyPressEvent(e)

    def _los(self) -> None:
        """Funktion der Zeile ausführen."""
        b = self.fenster.befehle
        if self.f.art == "menue":
            m = b.klappe(self.f.klappe)
            if m is not None:
                m.popup(self.mapToGlobal(QPoint(0, self.height())))
                self._menue = m
            return
        fenster = self.fenster
        fenster.zusatz_seite = "links" if self._in_navigation() else "rechts"      # ein Fenster öffnet sich in der Leiste, in der man geklickt hat
        try:
            b.tun(self.f.tun, self)
        finally:
            fenster.zusatz_seite = "rechts"
        self.aktualisieren()

    def _in_navigation(self) -> bool:
        """Wahr, wenn die Zeile in der Navigation liegt."""
        w = self.parentWidget()
        while w is not None:
            if type(w).__name__ == "NavigationPanel":
                return True
            w = w.parentWidget()
        return False

    def _beschreibung(self, an: bool | None = None) -> str:
        """Was ein Bildschirmleser zusätzlich zum Namen hört: Art, Zustand, Hinweis, Kürzel."""
        teile = {"schalter": "Schalter, " + ("an" if an else "aus"), "menue": "Menü, öffnet mit Eingabe oder Leertaste"}.get(self.f.art, "Knopf, Eingabe oder Leertaste führt aus")
        return ". ".join(t for t in (teile, self.f.hinweis, f"Tastenkürzel {self.f.kuerzel}" if self.f.kuerzel else "") if t)

    def aktualisieren(self) -> None:
        """Schaltzustand nachführen."""
        if self.f.art == "schalter":
            an = bool(self.fenster.befehle.zustand(self.f.tun))
            self.zustand.setText("an" if an else "aus"); eigenschaft(self.zustand, rolle="kapsel", status="an" if an else "aus")
            self.setAccessibleDescription(self._beschreibung(an))
        else:
            self.setAccessibleDescription(self._beschreibung())
        if self.f.tun == "w.kiUebersetzen":
            self.untertitel.setText("Nach " + self.fenster.ki.konfig["sprache"])


class Werkbank(QScrollArea):
    """Die Zeilen eines Reiters; ``oben`` (optional) ist ein Widget über den Zeilen, etwa ein Hinweis."""

    def __init__(self, fenster, reiter: str, oben: QWidget | None = None, nur: set | None = None, ohne: set | None = None):
        """Baut Werkbank auf."""
        super().__init__()
        self.setWidgetResizable(True); self.setFrameShape(QFrame.NoFrame)
        self.setProperty("tafel", True)                                  # Fläche im Thema (Mint)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)           # der Rollbalken steht auf JEDER Seite (links und rechts): alle Karten gleich breit, gleiche Abstände
        host = QWidget(); v = _spalte("standard", host); v.setContentsMargins(0, 0, ABSTAND_MITTEL, 0); v.setSpacing(ABSTAND_KLEIN)      # rechts Abstand zum Rollbalken
        if oben is not None:
            v.addWidget(oben)
        self.zeilen = [FunktionsZeile(f, fenster) for f in fuer_reiter(reiter) if (nur is None or f.tun in nur) and (ohne is None or f.tun not in ohne)]
        raster = KartenRaster(abstand=6, spalten_fest=1)              # Raster-Baustein, eine Spalte untereinander; alle Karten gleich groß (gleiche Zeileneinheit)
        for z in self.zeilen:
            raster.addWidget(z)
        v.addLayout(raster)
        v.addStretch(1)
        self.setWidget(host)

    def aktualisieren(self) -> None:
        """Alle Zeilen nachführen."""
        for z in self.zeilen:
            z.aktualisieren()
