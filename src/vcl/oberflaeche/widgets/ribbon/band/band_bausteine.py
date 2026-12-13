"""Hilfswidgets und Kurztexte des Menübandes."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from PySide6.QtCore import QEvent, QPropertyAnimation, QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtWidgets import QCheckBox, QScrollArea, QSizePolicy, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.felder import UeberlaufLeiste
from vcl.oberflaeche.widgets.bausteine.abstaende import BANDTRENNER_ANTEIL, BANDTRENNER_MISCHUNG, BREITE_GRUPPENTRENNER, PADDING_BANDKNOPF, SCHRIFT_BANDKNOPF
from vcl.oberflaeche.widgets.bausteine.rahmen import kopf_grund
from vcl.oberflaeche.widgets.bausteine.tastaturnavigation import HILFE
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe


class _GruppenTrenner(QWidget):
    """Abstand zwischen zwei Bandgruppen mit einem kurzen, blassen Strich in der Mitte: genau ein physischer Bildpunkt breit, nur ein Teil der Höhe
    (``BANDTRENNER_ANTEIL``), Farbe aus der aktuellen Palette (Bandhintergrund leicht zur Mittelfarbe gemischt); folgt dem Themenwechsel von selbst,
    weil bei jedem Zeichnen neu gemischt wird. Getrennt wird durch die Breite (``BREITE_GRUPPENTRENNER``), nicht durch eine harte Linie."""

    def __init__(self):
        """Baut _GruppenTrenner auf."""
        super().__init__()
        self.setFixedWidth(BREITE_GRUPPENTRENNER)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)

    def paintEvent(self, _ev):
        """Zeichnet das Widget."""
        pal = self.palette()
        a, b, m = pal.color(pal.ColorRole.Button), pal.color(pal.ColorRole.Mid), BANDTRENNER_MISCHUNG
        farbe = QColor(*(round(x * (1 - m) + y * m) for x, y in ((a.red(), b.red()), (a.green(), b.green()), (a.blue(), b.blue()))))
        d = self.devicePixelRatioF() or 1.0
        p = QPainter(self)
        x = round(self.width() / 2 * d) / d                               # auf einen physischen Punkt gerastert
        laenge = self.height() * BANDTRENNER_ANTEIL
        p.fillRect(QRectF(x, (self.height() - laenge) / 2, 1.0 / d, laenge), farbe)


class _BandSeite(QScrollArea):
    """Eine Seite des Bandes. Ist sie breiter als das Fenster, erscheinen am Rand Pfeile zum Blättern (‹ und ›), wie in der Vorlage Writer;
    das Mausrad blättert ebenfalls. Der Rollbalken bleibt weg — er würde die Knöpfe verdecken."""
    SCHRITT = 0.6                              # Anteil der sichtbaren Breite je Klick

    def __init__(self):
        """Baut _BandSeite auf."""
        super().__init__()
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.pfeile: dict[str, QToolButton] = {}
        for seite, zeichen in (("links", "‹"), ("rechts", "›")):
            b = werkzeugknopf("standard", zeichen, tooltip="Weiter nach " + seite, name="Band nach " + seite + " blättern", flach=False, eltern=self,
                              aktion=lambda s=seite: self.blaettern(-1 if s == "links" else 1))
            b.setAutoRepeat(True); b.setAutoRepeatDelay(350); b.setAutoRepeatInterval(120)
            b.setCursor(Qt.ArrowCursor); b.setFocusPolicy(Qt.StrongFocus)
            eigenschaft(b, rolle="bandpfeil")
            b.hide()
            self.pfeile[seite] = b
        leiste = self.horizontalScrollBar()
        leiste.valueChanged.connect(self._pfeile_zeigen)
        leiste.rangeChanged.connect(self._pfeile_zeigen)
        self._anim = QPropertyAnimation(leiste, b"value", self)
        self._anim.setDuration(160)

    def blaettern(self, richtung: int) -> None:
        """Bandseite seitwärts rollen."""
        leiste = self.horizontalScrollBar()
        ziel = leiste.value() + richtung * max(120, int(self.viewport().width() * self.SCHRITT))
        self._anim.stop()
        self._anim.setStartValue(leiste.value())
        self._anim.setEndValue(max(leiste.minimum(), min(leiste.maximum(), ziel)))
        self._anim.start()

    def _pfeile_zeigen(self, *_) -> None:
        """Rollpfeile ein- oder ausblenden."""
        leiste = self.horizontalScrollBar()
        mehr = leiste.maximum() > 0
        self.pfeile["links"].setVisible(mehr and leiste.value() > 0)
        self.pfeile["rechts"].setVisible(mehr and leiste.value() < leiste.maximum())
        self._pfeile_legen()

    def _pfeile_legen(self) -> None:
        """Rollpfeile anordnen."""
        h = self.viewport().height()
        w = 22
        self.pfeile["links"].setGeometry(0, 0, w, h)
        self.pfeile["rechts"].setGeometry(self.width() - w, 0, w, h)
        for b in self.pfeile.values():
            b.raise_()

    def resizeEvent(self, ev):
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(ev)
        self._pfeile_zeigen()

    def wheelEvent(self, ev):
        """Reagiert auf das Mausrad."""
        leiste = self.horizontalScrollBar()
        if leiste.maximum() > 0:
            d = ev.angleDelta().x() or ev.angleDelta().y()
            leiste.setValue(leiste.value() - d)
            ev.accept()
        else:
            super().wheelEvent(ev)


# Sichtbare Kurztexte der Knöpfe: kurz, einfache Wörter, leicht lesbar (auch bei Lese-Rechtschreib-Schwäche). Der volle Name bleibt der Hinweistext
# und der Schlüssel der Funktion; Menüeinträge behalten den vollen Namen.
KURZ = {
    'Zwischen Kopf- und Fußzeile wechseln': 'Kopf/Fuß wechseln',
    'Optionen für Kopf- und Fußzeile': 'Optionen',
    'Ausrichtungstabstopp einfügen': 'Tabstopp',
    'Mit vorheriger verknüpfen': 'Wie vorher',
    'Nächste Kopfzeile': 'Weiter',
    'Vorige Kopfzeile': 'Zurück',
    'Transparente Farbe einstellen': 'Transparenz',
    'Größe und Seitenverhältnis …': 'Größe',
    'Seitenverhältnis sperren': 'Maße sperren',
    'Verhältnis sperren': 'Maße sperren',
    'Eine Ebene nach hinten': 'Nach hinten',
    'Eine Ebene nach vorne': 'Nach vorn',
    'Zuschneiden nach Maß …': 'Auf Maß',
    'Bilder komprimieren': 'Komprimieren',
    'Kontrast verringern': 'Kontrast −',
    'Kontrast erhöhen': 'Kontrast +',
    'Größe zurücksetzen': 'Größe zurück',
    'Bild zurücksetzen': 'Zurücksetzen',
    'Textumbruch Stil': 'Umbruch',
    'Textumbruch / Position': 'Umbruch',
    'Auf Seitenbreite': 'Seitenbreite',
    'Alternativtext …': 'Alt-Text',
    'Bild entfernen': 'Entfernen',
    'Layout von rechts nach links': 'Von rechts',
    'Aufzählungszeichen einfügen': 'Aufzählung',
    'Level reduzieren': 'Ebene runter',
    'Level erhöhen': 'Ebene hoch',
    'Seitenleiste Schreibhilfe': 'Seitenleiste',
    'Dokumentprüfung': 'Prüfung',
    'Wortvorhersage': 'Vorhersage',
    'Silbentrennung': 'Trennung',
    'Abschnittsnavigationsbereich': 'Abschnitte',
    'Abschnitt löschen': 'Abschnitt −',
    'Änderungen nachverfolgen': 'Änderungen',
    'Bearbeitung einschränken': 'Einschränken',
    'Kommentar einfügen': 'Kommentar',
    'Tabellenformatvorlagen': 'Tabellenstile',
    'Rahmenlinien ein/aus': 'Rahmen',
    'Zellenschattierung': 'Zellfarbe',
    'Gebänderte Zeilen': 'Zeilenband',
    'Gruppierung aufheben': 'Lösen',
    'Text in der Form …': 'Text in Form',
    'Formen einfügen': 'Formen',
    'Form bearbeiten': 'Bearbeiten',
    'Verknüpfung erstellen': 'Verknüpfen',
    'Suchen oder ersetzen': 'Suchen',
    'Kopf- und Fußzeile': 'Kopf/Fuß',
    'Datum und Uhrzeit': 'Datum',
    'Abbildungsverzeichnis': 'Abbildungen',
    'Literaturverzeichnis': 'Literatur',
    'Inhaltsverzeichnis': 'Inhalt',
    'Eintrag festlegen': 'Eintrag',
    'Quellen verwalten': 'Quellen',
    'Fußnote einfügen': 'Fußnote',
    'Endnote einfügen': 'Endnote',
    'Zitat einfügen': 'Zitat',
    'Navigationsbereich': 'Navigation',
    'Weitere Ansichten': 'Ansichten',
    'Register anpassen': 'Anpassen',
    'Gitternetzlinien': 'Seitenraster',
    'Weitere Anzeigen': 'Mehr',
    'Genko-Einstellung': 'Genko',
    'Auswahlbereich': 'Auswahl',
    'Formatvorlage zurücksetzen': 'Stil zurück',
    'Gitternetzlinien anzeigen': 'Tabellenlinien',
    'Tabelleneigenschaften': 'Eigenschaften',
    'Darüber einfügen': 'Zeile oben',
    'Darunter einfügen': 'Zeile unten',
    'Links einfügen': 'Spalte links',
    'Rechts einfügen': 'Spalte rechts',
    'Tabelle sortieren': 'Sortieren',
    'Originalgröße': 'Original',
    'AutoKorrektur': 'Korrektur',
    'Silben farbig': 'Silbenfarben',
    'Thesaurus': 'Synonyme',
    'Markup anzeigen': 'Markierungen',
    'Einstellungen': 'Optionen',
    'Absatzabstand': 'Abstand',
    'Format übertragen': 'Format kopieren',
}


def _kurz(name: str) -> str:
    """Kurzform eines Namens."""
    return KURZ.get(name, name)


def _mit_kuerzel(name: str) -> str:
    """Hinweistext eines Knopfes; steht der Name in der Kürzel-Tabelle (``vcl/oberflaeche/widgets/bausteine/tastaturnavigation/kuerzel.py``), kommt das Tastenkürzel dahinter."""
    for _gruppe, zeilen in HILFE:
        for taste, text in zeilen:
            if text == name and " / " not in taste:
                return f"{name} ({taste})"
    return name


def _zweizeilig(text: str) -> str:
    """Langen Text auf zwei Zeilen verteilen."""
    if len(text) <= 12 or " " not in text:
        return text
    mitte = len(text) // 2
    i = min((i for i, c in enumerate(text) if c == " "), key=lambda i: abs(i - mitte))
    return text[:i] + "\n" + text[i + 1:]


# „Sendungen“ gehört nicht zur neuen Struktur (Datei … Ansicht): vorhanden, aber erst nach Register anpassen sichtbar —
# bis dahin über die Menüleiste (Ansicht ▸ Oberfläche ▸ Menüleiste) erreichbar.
STANDARD_VERSTECKT = ("Sendungen",)


class _ReiterLeiste(UeberlaufLeiste):
    """Reiterleiste mit abgesetzten Kontextreitern."""
    doppelt = Signal()
    LUECKE = 10          # Abstand links und rechts um einen Kontext-Reiter
    LUECKE_KOMPAKT = 5
    DECKKRAFT_RUHEND = 70    # Füllung des nicht gewählten Kontext-Reiters (0–255)

    def mouseDoubleClickEvent(self, ev):
        """Reagiert auf einen Doppelklick."""
        self.doppelt.emit()
        super().mouseDoubleClickEvent(ev)

    def ist_kontext(self, i: int) -> bool:
        """Wahr bei einem Kontextreiter."""
        return self.tabData(i) == "kontext"

    def tabSizeHint(self, i):
        """Größe des Reiters."""
        sz = super().tabSizeHint(i)
        if self.ist_kontext(i):
            sz.setWidth(sz.width() + 2 * self._luecke())
        return sz

    def _luecke(self) -> int:
        """Abstand vor den Kontextreitern."""
        return self.LUECKE_KOMPAKT if self.property("kompakt") else self.LUECKE

    def paintEvent(self, ev):
        """Zeichnet das Widget."""
        super().paintEvent(ev)
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        dunkel = self.palette().window().color().lightness() < 128
        akzent = QColor(Farbe.KONTEXT or (Farbe.AKZENT_DUNKEL if dunkel else Farbe.AKZENT))
        erster = True
        for i in range(self.count()):
            if not self.gezeigt(i) or not self.ist_kontext(i):
                continue
            tr = self.tabRect(i)
            p.fillRect(tr, QColor(kopf_grund()))                        # die Pille des Stylesheets weg: der Kontext-Reiter zeichnet seine eigene, gleich hoch
            r = tr.adjusted(self._luecke(), 0, -self._luecke(), 0)
            if erster:                       # Trenner zwischen normalen und Kontext-Reitern
                x = self.tabRect(i).left() + 2
                p.setPen(self.palette().mid().color())
                p.drawLine(x, r.top() + r.height() // 4, x, r.bottom() - r.height() // 4)
                erster = False
            aktiv = i == self.currentIndex()
            fl = QColor(akzent)
            if not aktiv:
                fl.setAlpha(self.DECKKRAFT_RUHEND)                      # immer eine gefüllte Pille ohne Rahmen: gewählt kräftig, sonst blass
            p.setPen(Qt.NoPen); p.setBrush(fl)
            p.drawRoundedRect(r, r.height() / 2, r.height() / 2)
            f = QFont(self.font()); f.setBold(aktiv); p.setFont(f)
            p.setPen(QColor(Farbe.KONTEXT_SCHRIFT) if aktiv else (QColor(Farbe.KONTEXT_TEXT) if dunkel else akzent))
            p.drawText(r, Qt.AlignCenter, self.tabText(i))
        p.end()


class _ReiterMitte(QWidget):
    """Platz der Reiter bei „Menübandreiter zentriert“: die Reiter stehen in der Mitte des ganzen Kopfes, nicht nur in der Mitte des Platzes
    rechts vom Schnellzugriff. Reicht der Platz dafür nicht, rücken sie so weit nach links wie nötig."""

    def __init__(self, reiter: UeberlaufLeiste):
        """Nimmt die Reiterleiste auf; sie verteilt ihre Reiter nach der Breite dieses Platzes."""
        super().__init__()
        self._reiter = reiter
        reiter.platz = self.width
        self._zeile = reihe("kein", self)
        self._zeile.addWidget(reiter)
        self._zeile.addStretch(1)

    def minimumSizeHint(self) -> QSize:
        """Der Ausgleich links zählt nicht zur Mindestbreite."""
        return self._reiter.minimumSizeHint()

    def _ausrichten(self) -> None:
        """Den Abstand links so setzen, dass die Mitte der Reiter auf der Mitte des Kopfes liegt."""
        kopf = self.parentWidget()
        if kopf is None:
            return
        breite = min(self._reiter.sizeHint().width(), self.width())
        links = kopf.width() / 2 - self.x() - breite / 2
        self._zeile.setContentsMargins(int(max(0, min(links, self.width() - breite))), 0, 0, 0)

    def resizeEvent(self, ev) -> None:
        """Reiter für die neue Breite verteilen und neu ausrichten."""
        super().resizeEvent(ev)
        self._reiter.neu_verteilen()
        self._ausrichten()

    def moveEvent(self, ev) -> None:
        """Ändert sich, was links davor steht (z. B. der Schnellzugriff), neu ausrichten."""
        super().moveEvent(ev)
        self._ausrichten()

    def event(self, ev) -> bool:
        """Kommen Reiter hinzu oder gehen (Kontextreiter), neu ausrichten."""
        if ev.type() == QEvent.LayoutRequest:
            self._ausrichten()
        return super().event(ev)


class _SperrKasten(QCheckBox):
    """Kontrollkästchen „Seitenverhältnis sperren“: Klick ruft ``bildSeitenverhaeltnis``; ``auffrischen`` holt den Zustand vom Bild."""

    def __init__(self, text: str, befehle):
        """Baut _SperrKasten auf."""
        super().__init__(text)
        self._b = befehle
        self.clicked.connect(self._klick)

    def _klick(self, an: bool):
        """Seitenverhältnis sperren oder freigeben."""
        if bool(self._b.an_bildSeitenverhaeltnis()) != an:
            self._b.bildSeitenverhaeltnis()
        self.auffrischen()

    def auffrischen(self):
        """Häkchen nachführen."""
        an = bool(self._b.an_bildSeitenverhaeltnis())
        if an != self.isChecked():
            self.blockSignals(True); self.setChecked(an); self.blockSignals(False)


class _FelderDict(dict):
    """Felder des Bandes: Reiter werden schrittweise gebaut; expliziter Zugriff auf ein fehlendes Feld baut alle Reiter."""

    def __init__(self, band):
        """Baut _FelderDict auf."""
        super().__init__()
        self._band = band

    def __missing__(self, key):
        """Fehlt ein Feld, alle Seiten bauen."""
        self._band._alle_bauen()
        return dict.__getitem__(self, key)

    def get(self, key, default=None):
        """Feld ohne Nachbauen holen."""
        return dict.get(self, key, default)

    def __contains__(self, key):
        """Prüfen ohne Nachbauen."""
        return dict.__contains__(self, key)


