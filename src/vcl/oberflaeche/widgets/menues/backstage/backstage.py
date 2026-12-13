"""Backstage-Ansicht des Reiters „Datei“: links die Befehlsliste, rechts die Seite zum gewählten Befehl.

Das Menü links folgt Kays Vorbild (Bildschirmfoto „Menü“). Befehle ohne eigene Seite (Speichern, Beenden)
führen sofort aus und schließen die Ansicht; PDF- und Bildexport, Neu (Vorlagen), Öffnen (Zuletzt verwendet und Dateiauswahl),
Speichern unter, Drucken, Dokumentverschlüsselung, Hilfe und Optionen zeigen ihre Seite rechts.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import RasterSpalte
from vcl.oberflaeche.widgets.bausteine.farben import grundschrift, rolle as _rolle

from vcl.oberflaeche.widgets.bausteine.zustaende import anwenden, raender, reihe as _reihe, spalte as _spalte

import os

from datetime import datetime

from PySide6.QtCore import QEventLoop, QSize, Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QKeySequence, QPainter, QPalette, QPen, QShortcut
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QDialog, QFrame, QLabel, QLineEdit, QListWidget, QListWidgetItem, QPushButton, QScrollArea,
    QStackedWidget, QStyledItemDelegate, QToolButton, QWidget,
)

import vcl.oberflaeche.widgets.bausteine.skalierung as daten
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.zustaende import befehlsseite_bauen as befehlsseite, gruppenkopf, inhaltsseite, seitenrahmen, zurueck_knopf
from vcl.oberflaeche.widgets.bausteine.symbole import datei_symbol
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.rahmen import Knopfzeile
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.zustaende import ZweiSpalter
from vcl.oberflaeche.widgets.dialoge.lesen_hilfe import erweiterungen_inhalt, handbuch_ansicht, tastenkuerzel_inhalt, ueber_inhalt
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, ABSTAND_GROSS, ABSTAND_KEIN, ABSTAND_KLEIN, ABSTAND_MITTEL, ABSTAND_SPALTE, ABSTAND_BLOCK, ABSTAND_NORMAL, BREITE_FELD_ORT, BREITE_NAMENSFELD, BREITE_NAVIGATION_BACKSTAGE, BREITE_NAVIGATION_OPTIONEN, BREITE_ZEILENHINWEIS, HOEHE_ABSTAND_LISTE, HOEHE_KNOPF, HOEHE_TRENNER_LISTE, HOEHE_ZEILE_ZULETZT, ICON_GROSS, ICON_KACHEL, ICON_KLEIN, ICON_KNOPF_GROSS, ICON_LISTE, ICON_NORMAL, PADDING_BACKSTAGE_KNOPF, PADDING_BACKSTAGE_ZURUECK, PADDING_LINKS_BACKSTAGE_LISTE, PADDING_NAVIGATION_EINTRAG, RADIUS_FELD, RADIUS_KLEIN, RAND_BACKSTAGE_SEITE, RAND_FUSS_BACKSTAGE, RAND_FUSS_RECHTS, RAND_KEIN, RAND_KOPF_LINKS, RAND_LISTENKOPF, RAND_ZEILE, RAND_ZEILE_BACKSTAGE, RAND_ZULETZT_ZEILE, SCHRIFT_LISTE, SCHRIFT_UEBERSCHRIFT, SCHRIFT_UEBERSCHRIFT_KLEIN
from vcl.oberflaeche.widgets.dialoge.optionen import OptionenAnsicht
from vcl.oberflaeche.widgets.seitenleisten.vorlagen import VorlagenGalerie
from .backstage_start_anschluss import BackstageStartBaustein
from .backstage_start_rahmen import startrahmen

# Das Menü links (Schlüssel, Beschriftung, Symbol, Art: "seite" | "tun" | "trenner", Ziel) steht in ressourcen/daten/datei_ansicht.json.
_DATEN = daten.lade("datei_ansicht")
# Die Bauer der Inhaltsseiten: ``inhaltsseiten[…]["bauer"]`` in datei_ansicht.json nennt einen dieser Namen.
_INHALTSBAUER = {"handbuch_ansicht": handbuch_ansicht, "tastenkuerzel_inhalt": tastenkuerzel_inhalt, "erweiterungen_inhalt": erweiterungen_inhalt,
                 "ueber_inhalt": ueber_inhalt}
EINTRAEGE = [(e["schluessel"], _t(e["text"]) if "text" in e else "", e.get("symbol", ""), e["art"], e.get("ziel")) for e in _DATEN.get("menue", [])]
MIT_DOKUMENT = tuple(e["schluessel"] for e in _DATEN.get("menue", []) if e.get("mit_dokument"))
MIT_PFEIL = tuple(e["schluessel"] for e in _DATEN.get("menue", []) if e.get("pfeil"))
SYMBOLE = _DATEN.get("symbole", {})
HAUPTSEITE = _DATEN["hauptseite"]                                    # die Hauptansicht des Dashboards: dorthin führt der Pfeil einer Ansicht über die ganze Breite


def symbol(name: str, px: int = ICON_LISTE):
    """Symbol der Dateiansicht."""
    return symbole.symbolbild(SYMBOLE.get(name, name), px)


class _Zeile(QStyledItemDelegate):
    """Zeichnet die Trennlinien quer über die Liste und den kleinen Pfeil rechts bei Einträgen mit eigener Seite."""

    def paint(self, p: QPainter, opt, idx):
        """Menüzeile zeichnen."""
        art = idx.data(ART)
        if art == "trenner":
            p.save()
            p.setPen(QPen(opt.palette.color(QPalette.Mid).lighter(130), 1))
            y = opt.rect.center().y()
            p.drawLine(opt.rect.left(), y, opt.rect.right(), y)
            p.restore()
            return
        super().paint(p, opt, idx)
        if idx.data(PFEIL):
            p.save()
            pm = symbole.symbolbild("chevron-right", ICON_KLEIN).pixmap(ICON_KLEIN, ICON_KLEIN)
            p.drawPixmap(opt.rect.right() - 18, opt.rect.center().y() - 7, pm)
            p.restore()


ART, PFEIL = Qt.UserRole + 1, Qt.UserRole + 2



class Backstage(BackstageStartBaustein, QWidget):
    """Ansicht „Datei“ mit ihren Seiten."""
    schliessen = Signal()
    nimmt_fenster_auf = True                                         # Zusatzfenster aus Seiten der Datei-Ansicht kommen hierher (``leiste_fuer``)

    def zusatz_ausfuehren(self, d: QDialog) -> bool:
        """Ein Zusatzfenster aus einer Seite der Datei-Ansicht zeigen und warten (wie ``d.exec()``). Kommt es aus einer Seite, deren Fenster
        Unterseiten werden (``fenster_als_unterseite``, zum Beispiel „Seite einrichten“ aus „Drucken“), steht es da wie jede Unterseite: oben
        der Pfeil mit seinem Namen zurück zur Seite, von der man kam, darunter sein Inhalt und direkt darunter seine Knopfzeile. Ein Fenster
        aus dieser Unterseite legt sich als weitere Unterseite darüber. Sonst geht es wie bisher als Fenster auf."""
        el = d.parentWidget()
        while el is not None and not getattr(el, "fenster_als_unterseite", False):
            el = el.parentWidget()
        if el is None:
            return QDialog.exec(d) == QDialog.Accepted
        vorher = self.stapel.currentWidget()
        d.setWindowFlags(Qt.Widget); d.setModal(False)
        if d.layout() is not None:
            d.layout().setContentsMargins(*RAND_KEIN)                     # den Rand gibt die Seite vor
        for z in d.findChildren(Knopfzeile):
            for k in z.findChildren(QPushButton):
                k.setFixedHeight(HOEHE_KNOPF)                            # EINE Knopfhöhe auf den Seiten der Datei-Ansicht (``dashboard_regeln``); sonst schneidet die Zeile sie ab
        seite, v = self._seite(d.windowTitle(), d.reject)
        seite.fenster_als_unterseite = True
        v.addWidget(d); v.addStretch(1)                                  # das Fenster in seiner Höhe: die Knopfzeile steht direkt unter dem Inhalt
        self._unterfenster.append((d, seite))
        self.stapel.addWidget(seite); self.stapel.setCurrentWidget(seite)
        schleife, ergebnis = QEventLoop(), []

        def verlassen(_i: int) -> None:
            """Eine andere Seite ist gewählt (Menü, neues Öffnen der Datei-Ansicht): wie „Abbrechen“."""
            if self.stapel.currentWidget() not in [s for _d, s in self._unterfenster]:
                d.reject()

        def beendet(r: int) -> None:
            """Fenster zu: zurück zur Seite, von der man kam, Unterseite räumen, Warten beenden."""
            if ergebnis:
                return
            ergebnis.append(r)
            self.stapel.currentChanged.disconnect(verlassen)
            self._unterfenster.remove((d, seite))
            d.setParent(None)                                            # der Aufrufer liest danach noch Werte aus dem Fenster
            if self.stapel.currentWidget() is seite and self.stapel.indexOf(vorher) >= 0:
                self.stapel.setCurrentWidget(vorher)
            self.stapel.removeWidget(seite); seite.deleteLater()
            schleife.quit()
        d.finished.connect(beendet)
        self.stapel.currentChanged.connect(verlassen)
        d.show(); d.setFocus(Qt.OtherFocusReason); d.focusNextChild()
        schleife.exec()
        return bool(ergebnis) and ergebnis[0] == QDialog.Accepted

    def hideEvent(self, e) -> None:
        """Die Datei-Ansicht geht zu: offene Fenster wie mit „Abbrechen“ schließen, das oberste zuerst."""
        for d, _seite in reversed(list(self._unterfenster)):
            d.reject()
        super().hideEvent(e)

    def __init__(self, fenster):
        """Baut Backstage auf."""
        super().__init__()
        self.w = fenster
        self.setObjectName("bsAnsicht")
        grundschrift(self)
        links = QWidget()
        links.setObjectName("bsLinks")
        ll = _spalte("listenkopf", links)
        self.liste = QListWidget()
        self.liste.setObjectName("bsListe")
        self.liste.setIconSize(QSize(ICON_LISTE, ICON_LISTE))
        self.liste.setFocusPolicy(Qt.StrongFocus)
        self.liste.setAccessibleName(_t("datei.navigation.name"))
        self.liste.setAccessibleDescription(_t("datei.navigation.beschreibung"))
        self.liste.setItemDelegate(_Zeile(self.liste))
        self.liste.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.liste.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        ll.addWidget(self.liste, 1)
        self._links = links                                          # bei den Optionen ausgeblendet
        self.rechts = QWidget()
        self.rechts.setObjectName("bsRechts")
        rl = _spalte("standard", self.rechts)
        self.stapel = QStackedWidget()
        rl.addWidget(self.stapel)
        # bildschirmbreit: die Menüleiste steht immer links (breit_ab=0 = ohne Umbruch), aber aus dem gemeinsamen Baustein
        self.spalten = ZweiSpalter(links, self.rechts, breit_ab=0, links_breite=BREITE_NAVIGATION_BACKSTAGE)
        lay = _spalte("kein", self); lay.addWidget(self.spalten)
        self.zeilen: dict[str, QListWidgetItem] = {}
        for schl, text, sym, art, _b in EINTRAEGE:
            it = QListWidgetItem(text)
            it.setData(ART, art)
            it.setData(PFEIL, schl in MIT_PFEIL)
            if art == "trenner":
                it.setFlags(Qt.NoItemFlags)
                it.setSizeHint(QSize(BREITE_ZEILENHINWEIS, HOEHE_TRENNER_LISTE))
                it.setText("")
            else:
                it.setIcon(symbol(sym))
                it.setSizeHint(QSize(BREITE_ZEILENHINWEIS, HOEHE_ABSTAND_LISTE))
            self.zeilen[schl] = it
            self.liste.addItem(it)
        self.liste.itemClicked.connect(self._gewaehlt)
        self.liste.itemActivated.connect(self._aktiviert)
        self.seiten: dict[str, QWidget] = {}
        self._herkunft: dict[str, str] = {}                          # Unterseite → die Seite, von der man zu ihr kam (Ziel ihres Pfeils)
        self._unterfenster: list[tuple[QDialog, QWidget]] = []       # offene Fenster als Unterseiten (Fenster, Seite), das oberste zuletzt
        QShortcut(QKeySequence(Qt.Key_Escape), self, activated=self._verlassen)
        self._frischen_sich_selbst = True

    # ---- Aufbau der Seiten (bei jedem Öffnen frisch, damit Zahlen und Listen stimmen) ----------------------------
    def oeffnen(self, seite: str = "zuletzt", unter: str | None = None):
        """``unter``: bei „optionen“ die Seite der Optionen, die gleich offen sein soll (z. B. „ki“)."""
        self._optionen_unter = unter
        self._links.show()
        while self.stapel.count():
            w = self.stapel.widget(0)
            self.stapel.removeWidget(w)
            w.deleteLater()
        self.seiten.clear()
        self._herkunft.clear()
        self._von_start = False                                      # erst das Zeigen der Startseite setzt es; die Optionen erben es dann
        haben_dok = self.w.current_tab() is not None
        for schl in MIT_DOKUMENT:
            self.zeilen[schl].setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable if haben_dok else Qt.NoItemFlags)
        if seite not in self._alle_seiten() or (not haben_dok and seite not in ("start", "zuletzt", "optionen")):
            seite = "zuletzt"
        self._zeigen(seite)

    @staticmethod
    def _alle_seiten() -> list[str]:
        """Alle Seitenziele."""
        ziele = [e["ziel"] for e in _DATEN["menue"] if e["art"] == "seite"] + list(_DATEN["seiten"]) + _DATEN.get("zusatzseiten", []) + list(_DATEN.get("inhaltsseiten", {}))
        return list(dict.fromkeys(ziele))

    def _seite_sicher(self, schl: str) -> QWidget:
        """Seiten werden erst beim ersten Zeigen gebaut (Lazy Loading); jedes Öffnen der Ansicht beginnt frisch."""
        w = self.seiten.get(schl)
        if w is None:
            if schl in _DATEN["seiten"]:
                w = self._aus_beschreibung(schl)
            elif schl in _DATEN.get("inhaltsseiten", {}):
                w = self._inhaltsseite(schl)
            else:
                w = getattr(self, "_" + schl)()
            self.seiten[schl] = w
            self.stapel.addWidget(w)
        return w

    def optionen_seite(self) -> str | None:
        """Schlüssel der Optionenseite, die gerade offen ist (z. B. „ansicht“)."""
        a = getattr(self.seiten.get("optionen"), "_ansicht", None)
        it = a.baum.currentItem() if a is not None else None
        return it.data(0, 0x100) if it is not None else None

    def _optionen(self) -> QWidget:
        """Platzhalter: die Optionen werden erst gebaut, wenn die Seite zum ersten Mal gezeigt wird."""
        ph = QWidget()
        _spalte("kein", ph)
        ph._ansicht = None
        return ph

    def _optionen_zeigen(self) -> None:
        """Optionen anzeigen."""
        ph = self._seite_sicher("optionen")
        self._links.hide()                                           # die Optionen füllen die ganze Breite; das Menü ist für die Dauer weg
        if ph._ansicht is None:
            v = ph.layout()                                                     # keine Lücke zwischen Optionen und Fußleiste: die linke Fläche bleibt ganz
            kopf, zurueck = self._kopf_zurueck(_t("datei.optionen.zurueck"), self._verlassen)   # Pfeil und „Fertig“ führen dorthin zurück, wo man die Optionen betreten hat
            ph._ansicht = OptionenAnsicht(self.w, getattr(self, "_optionen_unter", None))
            fuss = QWidget(); fh = _reihe("kein", fuss)
            unten_links = QWidget(); unten_links.setObjectName("optLinks"); unten_links.setFixedWidth(BREITE_NAVIGATION_OPTIONEN)     # die linke Fläche läuft bis ganz unten durch
            unten_links.setAttribute(Qt.WA_StyledBackground, True)
            rechts_fuss = _reihe("fuss")
            fertig = knopf("standard", _t("datei.optionen.fertig"), objektname="optFertig", hand=True, aktion=self._verlassen)
            rechts_fuss.addStretch(1); rechts_fuss.addWidget(fertig)
            fh.addWidget(unten_links); fh.addLayout(rechts_fuss, 1)
            ph._kopf, ph._fertig, ph._zurueck = kopf, fertig, zurueck
            v.addWidget(kopf); v.addWidget(ph._ansicht, 1); v.addWidget(fuss)
        elif getattr(self, "_optionen_unter", None):
            ph._ansicht.gehe_zu(self._optionen_unter)

    def _verlassen(self) -> None:
        """Pfeil, „Fertig“ und Esc der Optionen: zurück, wo man sie betreten hat. Aus dem Dashboard ins Dashboard, sonst schließt sich die
        Dateiansicht und der Editor des Fensters (Writer, PDF, Präsentation) ist wieder da; Esc auf anderen Seiten schließt die Dateiansicht.
        Ist ein Fenster als Unterseite offen, bricht Esc es ab (zurück zur Seite, von der man kam)."""
        if self._unterfenster:
            self._unterfenster[-1][0].reject()
            return
        if self._von_start and self.stapel.currentWidget() is self.seiten.get("optionen"):
            self._zeigen("start")
        else:
            self.schliessen.emit()

    @staticmethod
    def _kopf_zurueck(text: str, aktion, breite: int = BREITE_NAVIGATION_OPTIONEN) -> tuple[QWidget, QPushButton]:
        """Kopfzeile einer Ansicht über die ganze Breite (Optionen, Handbuch): links der Pfeil-Knopf mit dem Namen der Ansicht als Rückweg."""
        kopf = QWidget(); kopf.setObjectName("optKopf")
        kh = _reihe("kein", kopf)
        kopf_links = QWidget(); kopf_links.setObjectName("optLinks"); kopf_links.setFixedWidth(breite)         # die linke Fläche beginnt schon in der Kopfzeile
        kopf_links.setAttribute(Qt.WA_StyledBackground, True)
        kl = _reihe("kopf", kopf_links)
        zurueck = zurueck_knopf(text, aktion)                         # derselbe Knopf wie auf jeder Unterseite
        kl.addWidget(zurueck); kl.addStretch(1)
        kh.addWidget(kopf_links); kh.addStretch(1)
        return kopf, zurueck

    @staticmethod
    def _ist_unterseite(schl: str) -> bool:
        """Eine Seite, die nicht direkt im Menü steht, sondern von einer anderen Seite aus geöffnet wird."""
        return schl not in {e[4] for e in EINTRAEGE if e[3] == "seite"}

    def _eltern(self, schl: str) -> str:
        """Wohin der Pfeil einer Unterseite führt: zu der Seite, von der man kam; sonst zu der, zu der sie gehört; sonst in die Hauptansicht."""
        return self._herkunft.get(schl) or _DATEN.get("inhaltsseiten", {}).get(schl, {}).get("gehoert_zu") or HAUPTSEITE

    def _rueckweg(self, schl: str):
        """Die Aktion des Pfeils im Titel einer Unterseite; Seiten aus dem Menü haben keinen (``None``)."""
        return (lambda: self._zeigen(self._eltern(schl))) if self._ist_unterseite(schl) else None

    def _zeigen(self, schl: str):
        """Seite anzeigen."""
        vorher = next((k for k, w in self.seiten.items() if w is self.stapel.currentWidget()), None)
        if self._ist_unterseite(schl) and vorher is not None and vorher != schl:
            self._herkunft[schl] = vorher
        self._links.setVisible(not _DATEN.get("inhaltsseiten", {}).get(schl, {}).get("vollbreit", False))   # eine Ansicht über die ganze Breite bringt ihre eigene Navigation mit
        if schl != "optionen":
            self._von_start = schl == "start"                        # dorthin führt dann der Pfeil der Optionen zurück
        startrahmen(self.w, schl == "start" or (schl == "optionen" and self._von_start))   # Optionen des Dashboards ohne das Menüband des Writers
        self._seite_sicher(schl)
        zeigen = getattr(self, f"_{schl}_zeigen", None)                 # Seiten, die erst beim Zeigen fertig gebaut werden
        if zeigen is not None:
            zeigen()
        self.stapel.setCurrentWidget(self.seiten[schl])
        menue = self._eltern(schl) if self._ist_unterseite(schl) else schl                       # eine Unterseite hebt den Menüpunkt hervor, von dem man kam
        zeile = next((self.zeilen[e[0]] for e in EINTRAEGE if e[3] == "seite" and e[4] == menue), None)
        if zeile is None:
            self.liste.clearSelection()
            self.liste.setCurrentItem(None)
        else:
            self.liste.setCurrentItem(zeile)

    def _aktiviert(self, it: QListWidgetItem):
        """Eingabetaste in der Liste; ein Mausklick meldet sich zugleich über ``itemClicked`` und darf nicht doppelt wirken."""
        if QApplication.mouseButtons() == Qt.NoButton:
            self._gewaehlt(it)

    def _gewaehlt(self, it: QListWidgetItem):
        """Menüeintrag ausführen."""
        schl = next(k for k, v in self.zeilen.items() if v is it)
        art, ziel = next((e[3], e[4]) for e in EINTRAEGE if e[0] == schl)
        if art == "seite":
            self._zeigen(ziel)
        elif art == "tun":
            self.schliessen.emit()
            self.w.befehle.tun(ziel)

    def _speicherort(self):
        """Ordner des aktuellen Dokuments."""
        t = self.w.current_tab()
        if t and t.path and os.path.exists(t.path):
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(os.path.abspath(t.path))))
        else:
            self.w.statusBar().showMessage(_t("datei.speicherort.fehlt"), 5000)

    # ---- Bausteine -------------------------------------------------------------------------------------------
    def _seite(self, titel: str, zurueck=None) -> tuple[QScrollArea, RasterSpalte]:
        """Seitenrahmen mit Titel."""
        return seitenrahmen(titel, zurueck)

    @staticmethod
    def _gruppe(v: RasterSpalte, text: str, hinweis: str = ""):
        """Gruppenüberschrift."""
        gruppenkopf(v, text, hinweis)

    def _inhaltsseite(self, schluessel: str) -> QWidget:
        """Seiten, deren Inhalt ein Fachmodul liefert (z. B. die Hilfe): sie erscheinen im Dashboard selbst, nie in einer Seitenleiste."""
        spec = _DATEN["inhaltsseiten"][schluessel]
        inhalt = _INHALTSBAUER[spec["bauer"]]()
        if spec.get("vollbreit"):                                    # wie die Optionen: ohne Menü, oben der Pfeil zurück zur Seite, von der man kam
            w = QWidget(); w.setObjectName("bsInhalt")
            v = _spalte("kein", w)
            kopf, _zurueck = self._kopf_zurueck(_t(spec["titel"]), self._rueckweg(schluessel),
                                                getattr(getattr(inhalt, "spalten", None), "links_breite", None) or BREITE_NAVIGATION_OPTIONEN)   # der Kopf ist so breit wie die Navigation der Ansicht
            v.addWidget(kopf); v.addWidget(inhalt, 1)
            return w
        return inhaltsseite(_t(spec["titel"]), inhalt, spec.get("scrollen", True), self._rueckweg(schluessel))

    def _aus_beschreibung(self, schluessel: str) -> QWidget:
        """Seiten, die nur aus Titel, Gruppen und Befehlsknöpfen bestehen (Hilfe, Speichern unter, Öffnen mit): Inhalt aus der Datendatei."""
        def ausloeser(k: dict) -> None:
            """Aktion zu einer Kachel bilden."""
            if "seite" in k:
                self._zeigen(k["seite"])
            elif "aktion" in k:
                getattr(self, "_" + k["aktion"])()
            else:
                self.schliessen.emit(); self.w.befehle.tun(k["befehl"])
        return befehlsseite(_DATEN["seiten"][schluessel], ausloeser, lambda k: "befehl" not in k or self.w.befehle.hat(k["befehl"]),
                            self._rueckweg(schluessel))

    # ---- Seiten ------------------------------------------------------------------------------------------------
    def _zuletzt(self):
        """Rechts neben dem Menü: die zuletzt verwendeten Dateien (Name, Ordner, Datum; ✕ nimmt sie aus der Liste)."""
        sa, v = self._seite("")
        anwenden(v, "zuletzt_liste")
        kopf = _reihe("standard")
        t = QLabel(_t("datei.zuletzt.titel")); t.setObjectName("bsZuletzt")
        oeffnen = knopf("standard", _t("datei.zuletzt.weitere"), objektname="optFertig", symbol="oeffnen", symbolgroesse="gross", symbol_einpassen=True, hand=True,
                        tooltip=_t("datei.zuletzt.weitere.tipp"), name=_t("datei.zuletzt.weitere"), aktion=lambda: (self.schliessen.emit(), self.w.open_dialog()))
        kopf.addWidget(t); kopf.addStretch(1)
        v.addLayout(kopf)
        v.addSpacing(ABSTAND_NORMAL)
        knoepfe = _reihe("standard"); knoepfe.addWidget(oeffnen); knoepfe.addStretch(1)   # direkt unter der Überschrift
        v.addLayout(knoepfe)
        v.addSpacing(ABSTAND_BLOCK)
        pfade = self.w.settings.recent()
        if not pfade:
            h = QLabel(_t("datei.zuletzt.leer"))
            h.setObjectName("bsHinweis")
            v.addWidget(h)
        heim = os.path.expanduser("~")
        for p in pfade:
            zeile = _reihe("eng")
            ordner = os.path.dirname(p)
            ordner = ("~" + ordner[len(heim):] if ordner.startswith(heim) else ordner) + "/"
            sym = datei_symbol(p)                                    # vollständiges, formatspezifisches Blatt
            k = knopf("standard", objektname="bsDatei", hand=True, name=os.path.basename(p), tooltip=p,              # sichtbar sind Name, Ordner und Datum als eigene Zeilen
                      symbol_einpassen=False, aktiv=os.path.exists(p), aktion=lambda p=p: (self.schliessen.emit(), self.w.open_path(p)))
            k.setIcon(sym if not sym.isNull() else symbol("datei", ICON_KACHEL))
            k.setIconSize(QSize(ICON_KACHEL, ICON_KACHEL))
            text = _spalte("kein")
            name = QLabel(os.path.basename(p)); name.setAttribute(Qt.WA_TransparentForMouseEvents)
            ort = QLabel(ordner); ort.setObjectName("bsHinweis"); ort.setAttribute(Qt.WA_TransparentForMouseEvents)
            ort.setMaximumWidth(BREITE_FELD_ORT)
            ort.setText(ort.fontMetrics().elidedText(ordner, Qt.ElideRight, 380))
            text.addWidget(name); text.addWidget(ort)
            innen = _reihe("zuletzt", k)
            innen.addLayout(text); innen.addStretch(1)
            try:
                datum = datetime.fromtimestamp(os.path.getmtime(p))
                heute = datetime.now().date() == datum.date()
                d = QLabel((_t("datei.zuletzt.heute") + datum.strftime("%H:%M")) if heute else datum.strftime("%d.%m. %H:%M"))
            except OSError:
                d = QLabel("")
            d.setObjectName("bsHinweis"); d.setAttribute(Qt.WA_TransparentForMouseEvents)
            innen.addWidget(d)
            weg = werkzeugknopf("standard", objektname="bsKlein", symbolbild=symbol("weg", ICON_KLEIN), bildgroesse=QSize(ICON_KLEIN, ICON_KLEIN), flach=False,
                                tooltip=_t("datei.zuletzt.entfernen"), hand=True, aktion=lambda p=p: (self.w.settings.remove_recent(p), self.oeffnen("zuletzt")))
            zeile.addWidget(k, 1); zeile.addWidget(weg)
            v.addLayout(zeile)
        v.addStretch(1)
        return sa

    def _vorlage(self) -> QWidget:
        """Platzhalter: die Galerie mit den Vorschauen wird erst gebaut, wenn die Seite gezeigt wird."""
        ph = QWidget()
        _spalte("kein", ph)
        ph._ansicht = None
        return ph

    def _vorlage_zeigen(self) -> None:
        """Seite Vorlage zeigen."""
        ph = self._seite_sicher("vorlage")
        if ph._ansicht is None:
            g = VorlagenGalerie(self.w.settings, self.w.current_tab() is not None, self.w.benutzerdaten())
            g.gewaehlt.connect(lambda art, wert: (self.schliessen.emit(), self.w.neu_aus_wahl(art, wert)))
            g.als_vorlage.connect(lambda ziel: (self.schliessen.emit(), self.w.als_vorlage_speichern(ziel or None)))
            ph.layout().addWidget(g); ph._ansicht = g
        else:
            ph._ansicht.neu_lesen()

    def _drucken(self) -> QWidget:
        """Platzhalter: das Druckfenster samt Vorschau wird erst gebaut, wenn die Seite gezeigt wird."""
        ph = QWidget()
        _spalte("kein", ph)
        ph._ansicht = None
        return ph

    def _pdf(self) -> QWidget:
        """Platzhalter für den eingebetteten PDF-Export, frisch je Öffnen des Datei-Menüs."""
        ph = QScrollArea()
        ph.setObjectName("bsSeite")
        ph.setWidgetResizable(True)
        ph.setFrameShape(QFrame.NoFrame)
        ph._ansicht = None
        return ph

    def _pdf_zeigen(self) -> None:
        """Seite PDF-Export zeigen."""
        ph = self._seite_sicher("pdf")
        if ph._ansicht is None:
            ph._ansicht = self.w.pdf_export_widget()
            ph.setWidget(ph._ansicht)

    def _bild(self) -> QWidget:
        """Platzhalter für den Bildexport in der rechten Menüspalte."""
        ph = QScrollArea()
        ph.setObjectName("bsSeite")
        ph.setWidgetResizable(True)
        ph.setFrameShape(QFrame.NoFrame)
        ph._ansicht = None
        return ph

    def _bild_zeigen(self) -> None:
        """Seite Bildexport zeigen."""
        ph = self._seite_sicher("bild")
        if ph._ansicht is None:
            ph._ansicht = self.w.bild_export_widget()
            ph.setWidget(ph._ansicht)

    def _drucken_zeigen(self) -> None:
        """Seite Drucken zeigen."""
        ph = self._seite_sicher("drucken")
        t = self.w.current_tab()
        if ph._ansicht is not None or t is None:
            return
        v = ph.layout()
        ph._ansicht = self.w.druck_ansicht(t)
        v.addWidget(ph._ansicht, 1)
        fuss = _reihe("fuss")
        hilfe = knopf("standard", _t("datei.drucken.hilfe"), rolle="aktion", aktion=self.w.druck_hilfe)
        drucken = knopf("standard", _t("datei.drucken.drucken"), objektname="optFertig", standard=True, hand=True)
        drucken.clicked.connect(lambda: (self.schliessen.emit(), self.w.drucke_nach_wahl(t, ph._ansicht.ergebnis())))
        ph._ansicht.geaendert.connect(lambda: drucken.setEnabled(ph._ansicht.gueltig()))
        fuss.addWidget(hilfe); fuss.addStretch(1); fuss.addWidget(drucken)
        ph._ansicht.fuss_anfuegen(fuss)

    def _schuetzen(self):
        """Seite Dokument schützen."""
        sa, v = self._seite(_t("datei.schuetzen.titel"))
        t = self.w.current_tab()
        self._gruppe(v, _t("datei.schuetzen.gruppe.kennwort"), _t("datei.schuetzen.gruppe.kennwort.hinweis"))
        kennwort_form = QWidget(); kg = FormularGitter(kennwort_form); raender(kg, "zeile"); kg.einspaltig = True; kg.beschriftung_voll = True
        kg.beschriftungsabstand = ABSTAND_GROSS; kg.zeilenabstand = ABSTAND_MITTEL
        kennwort = zeilenfeld("frei", platzhalter=_t("datei.schuetzen.kennwort"), passwort=True)
        bestaetigung = zeilenfeld("frei", platzhalter=_t("datei.schuetzen.bestaetigung"), passwort=True)
        kennwort.setAccessibleName(_t("datei.schuetzen.kennwort")); bestaetigung.setAccessibleName(_t("datei.schuetzen.bestaetigung.name"))
        kennwort.setEnabled(t is not None); bestaetigung.setEnabled(t is not None)
        kg.zeile(_t("datei.schuetzen.kennwort.beschriftung"), kennwort); kg.zeile(_t("datei.schuetzen.bestaetigung.beschriftung"), bestaetigung)
        v.addWidget(kennwort_form)

        hinweis = QLabel(_t("datei.schuetzen.warnung"))
        hinweis.setWordWrap(True); hinweis.setObjectName("bsHinweis"); v.addWidget(hinweis)
        status = QLabel(); status.setWordWrap(True); status.setObjectName("bsHinweis")
        if t is None:
            status.setText(_t("datei.kein_dokument"))
        elif t.meta.get("kennwort"):
            status.setText(_t("datei.schuetzen.status.geplant"))
        else:
            status.setText(_t("datei.schuetzen.status.ungeschuetzt"))
        v.addWidget(status)

        aktionen = _reihe("standard")
        setzen = knopf("standard", _t("datei.schuetzen.setzen"), objektname="optFertig", aktiv=t is not None)
        entfernen = knopf("standard", _t("datei.schuetzen.entfernen"), rolle="aktion", aktiv=bool(t and t.meta.get("kennwort")))
        aktionen.addWidget(setzen); aktionen.addWidget(entfernen); aktionen.addStretch(1); v.addLayout(aktionen)

        def setze_kennwort():
            """Kennwort setzen."""
            if not kennwort.text():
                status.setText(_t("datei.schuetzen.fehler.leer")); kennwort.setFocus(); return
            if kennwort.text() != bestaetigung.text():
                status.setText(_t("datei.schuetzen.fehler.verschieden")); bestaetigung.setFocus(); return
            t.meta["kennwort"] = kennwort.text(); t.editor.geaendert_setzen(True)
            kennwort.clear(); bestaetigung.clear(); entfernen.setEnabled(True)
            status.setText(_t("datei.schuetzen.status.gesetzt"))

        def entferne_kennwort():
            """Kennwort entfernen."""
            t.meta.pop("kennwort", None); t.editor.geaendert_setzen(True)
            kennwort.clear(); bestaetigung.clear(); entfernen.setEnabled(False)
            status.setText(_t("datei.schuetzen.status.entfernt"))

        setzen.clicked.connect(setze_kennwort); entfernen.clicked.connect(entferne_kennwort)

        self._gruppe(v, _t("datei.schuetzen.gruppe.datenschutz"), _t("datei.schuetzen.gruppe.datenschutz.hinweis"))
        for key, label, default in (
            ("sicherheit/markup_oeffnen", _t("datei.schuetzen.markup"), True),
            ("sicherheit/personendaten_weg", _t("datei.schuetzen.personendaten"), False),
        ):
            box = haken("standard", label, an=self.w.settings.get_bool(key, default))
            box.toggled.connect(lambda an, k=key: self.w.settings.set(k, an))
            v.addWidget(box)

        self._gruppe(v, _t("datei.schuetzen.gruppe.dokument"), _t("datei.schuetzen.gruppe.dokument.hinweis"))
        eigenschaften = knopf("standard", _t("datei.schuetzen.eigenschaften"), objektname="bsKnopf", hand=True, symbol="info", symbolgroesse="gross", symbol_merken=True,
                              tooltip=_t("datei.schuetzen.eigenschaften.tipp"), name=_t("datei.schuetzen.eigenschaften"), aktion=lambda: self._zeigen("info"))
        v.addWidget(eigenschaften)
        self._gruppe(v, _t("datei.schuetzen.gruppe.bearbeitung"), _t("datei.schuetzen.gruppe.bearbeitung.hinweis"))
        sperren = haken("standard", _t("datei.schuetzen.sperren"), an=bool(t and getattr(t, "gesperrt", False)), aktiv=t is not None)
        sperren.toggled.connect(lambda an: t and an != bool(getattr(t, "gesperrt", False)) and self.w.toggle_sperre())
        v.addWidget(sperren)
        self._gruppe(v, _t("datei.schuetzen.gruppe.signatur"), _t("datei.schuetzen.gruppe.signatur.hinweis"))
        k = knopf("standard", _t("datei.schuetzen.signatur"), objektname="bsKnopf", aktiv=False)
        v.addWidget(k)
        v.addStretch(1)
        return sa

    def _info(self):
        """Seite Informationen."""
        sa, v = self._seite(_t("datei.info.titel"), self._rueckweg("info"))
        t = self.w.current_tab()
        if t is None:
            h = QLabel(_t("datei.kein_dokument"))
            h.setObjectName("bsHinweis")
            v.addWidget(h)
            v.addStretch(1)
            return sa
        self._info_allgemein(v, t)
        self._info_statistik(v, t.editor)
        self._info_eigenschaften(v, t)
        v.addStretch(1)
        return sa

    def _info_allgemein(self, v, t):
        """Allgemeine Dateiangaben."""
        groesse = os.path.getsize(t.path) if t.path and os.path.exists(t.path) else None
        self._gruppe(v, _t("datei.info.gruppe.allgemein"))
        for name, wert in ((_t("datei.info.name"), t.title), (_t("datei.info.ort"), t.path or _t("datei.info.ungespeichert")),
                           (_t("datei.info.groesse"), f"{groesse / 1024:.1f} KB" if groesse is not None else "–"),
                           (_t("datei.info.papier"), f"{t.page.paper_name()} {_t('datei.info.quer') if t.page.landscape else _t('datei.info.hoch')}")):
            self._zeile(v, name, QLabel(str(wert)))

    def _info_statistik(self, v, ed):
        """Textstatistik."""
        text = ed.dokumenttext()
        absaetze = sum(1 for z in text.split("\n") if z.strip())
        self._gruppe(v, _t("datei.info.gruppe.statistik"))
        for name, wert in ((_t("datei.info.seiten"), ed.seitenanzahl), (_t("datei.info.absaetze"), absaetze), (_t("datei.info.woerter"), ed.wortzahl()),
                           (_t("datei.info.zeichen"), len(text.replace(" ", "").replace("\n", ""))), (_t("datei.info.zeichen_mit"), len(text.replace("\n", "")))):
            self._zeile(v, name, QLabel(str(wert)))

    def _info_eigenschaften(self, v, t):
        """Dokumenteigenschaften zum Bearbeiten."""
        self._gruppe(v, _t("datei.info.gruppe.eigenschaften"), _t("datei.info.gruppe.eigenschaften.hinweis"))
        for schl, name in (("author", _t("datei.info.verfasser")), ("title", _t("datei.info.titel_feld"))):
            e = zeilenfeld("frei", t.meta.get(schl, "") or "")
            e.editingFinished.connect(lambda e=e, s=schl, t=t: self._meta_setzen(t, s, e.text()))
            self._zeile(v, name, e)

    def _meta_setzen(self, t, schl: str, wert: str):
        """Eigenschaft speichern."""
        if (t.meta.get(schl, "") or "") != wert:
            t.meta[schl] = wert
            t.editor.geaendert_setzen(True)

    @staticmethod
    def _zeile(v: RasterSpalte, name: str, feld: QWidget):
        """Beschriftete Zeile."""
        row = _reihe("standard")
        n = QLabel(name)
        n.setFixedWidth(BREITE_NAMENSFELD)
        row.addWidget(n)
        row.addWidget(feld)
        row.addStretch(1)
        v.addLayout(row)
