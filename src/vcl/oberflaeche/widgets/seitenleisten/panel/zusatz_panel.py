"""Zusatzfenster in der Seitenleiste: ein Fenster (zum Beispiel „Nummerierung und Aufzählungszeichen“) öffnet sich nicht über dem Text, sondern als Seite
in der Seitenleiste — genau so lange, wie man die Einstellung bearbeitet, danach ist die Seitenleiste wieder wie vorher.

Die Breite der Seitenleiste ändert sich nie: der Inhalt bekommt einen Rollbereich ohne seitliche Leiste und passt sich an (``kompakt_machen()`` des Fensters,
falls vorhanden). Bedienung ohne Maus: der Fokus steht gleich im Fenster, Esc bricht ab, Tab läuft durch die Felder.

    seitenleiste.zusatz_ausfuehren(dialog)     # wie dialog.exec(): wartet, → True nach „OK“
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from typing import Callable

from PySide6.QtCore import QEventLoop, Qt
from PySide6.QtWidgets import QDialog, QFrame, QSizePolicy, QLabel, QScrollArea, QStackedWidget, QToolButton, QWidget
from vcl.oberflaeche.widgets.bausteine.zustaende import felder_angleichen, kurze_gruppen_ins_raster
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.schrift import trennlinie
from vcl.oberflaeche.widgets.bausteine.zustaende import PANEL_INHALT_RAND, rollflaeche, panel_kopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_UNTER_REITER, GROESSE_PANELKNOPF, ICON_NORMAL, MARGIN_OBEN_GRUPPE_ZUSATZ, MARGIN_RECHTS_ZUSATZ_REITER, PADDING_GRUPPENTITEL, PADDING_GRUPPE_OBEN, PADDING_ZUSATZ_REITER, RAND_KEIN, SCHRIFT_KLEIN
from vcl.oberflaeche.widgets.bausteine.rahmen import Knopfzeile
from vcl.oberflaeche.widgets.bausteine.felder import alle_flach
from vcl.oberflaeche.widgets.bausteine.zustaende import schmal_machen


def _umbrechen_bis(d: QDialog, innen: int, zugabe: int = 0) -> None:
    """Was nicht in ``innen`` Pixel passt, bricht um (``schmal_machen``), notfalls in mehreren Schritten schmaler. ``zugabe``: so viel darf das
    Fenster breiter sein (beim Öffnen zählt sein eigener Rand noch mit, den die Seite danach wegnimmt)."""
    breite = innen
    for _ in range(6):                                                              # was nicht in die Breite der Seitenleiste passt, bricht um
        schmal_machen(d, breite)
        zuviel = d.minimumSizeHint().width() - innen - zugabe
        if zuviel <= 0:
            break
        breite = max(240, breite - max(24, zuviel))


class _Seite(QWidget):
    """Eine Seite des Panels: oben der Inhalt des Fensters (rollt bei Bedarf, nie seitlich, steht oben in seiner natürlichen Höhe),
    unten angeheftet die Knopfzeile des Fensters — „Abbrechen“ und „OK“ sind immer zu sehen."""

    def __init__(self, d: QDialog):
        """Baut _Seite auf."""
        super().__init__()
        self.dialog = d
        v = _spalte("kein", self)
        halter = QWidget(); hv = _spalte("panel_inhalt", halter)                       # derselbe Innenrand wie Kopfzeile und Knopfzeile: der Inhalt steht bündig dazwischen
        if d.layout() is not None:
            d.layout().setContentsMargins(*RAND_KEIN)                                  # den Rand gibt das Panel vor, nicht das Fenster (sonst doppelt und zu breit)
        hv.addWidget(d); hv.addStretch(1)                                              # das Fenster bleibt in seiner Höhe, Platz darunter bleibt leer
        self.sa = rollflaeche(halter)                                                 # nie seitlich rollen: die Breite der Seitenleiste bleibt
        self.sa.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding); self.sa.setMinimumWidth(0)
        v.addWidget(self.sa, 1)
        self.knopfzeile = self._anheften(d)
        if self.knopfzeile is not None:
            self.knopfzeile.setContentsMargins(*RAND_KEIN)
            rand = QWidget(); rv = _spalte("panel_inhalt", rand); rv.addWidget(self.knopfzeile)
            linie = trennlinie()
            v.addWidget(linie); v.addWidget(rand)

    @staticmethod
    def _anheften(d: QDialog):
        """Die Knopfzeile des Fensters aus seinem Layout nehmen (sie bleibt mit dem Fenster verbunden)."""
        z = d.findChild(Knopfzeile)
        if z is None or z.parentWidget() is None or z.parentWidget().layout() is None:
            return None
        z.parentWidget().layout().removeWidget(z)
        z.setParent(None)
        return z

    def _einpassen(self) -> None:
        """Die Breite der Seitenleiste steht oft erst beim Zeigen fest: Ist die Seite schmaler, als ``oeffne`` annahm, bricht das Fenster jetzt um,
        statt rechts abgeschnitten zu werden."""
        if self.sa.widget() is None:
            return
        innen = self.sa.viewport().width() - (PANEL_INHALT_RAND[0] + PANEL_INHALT_RAND[2])
        if innen > 0 and self.dialog.minimumSizeHint().width() > innen:
            _umbrechen_bis(self.dialog, innen)

    def showEvent(self, e) -> None:
        """Beim Zeigen an die echte Breite anpassen."""
        super().showEvent(e)
        self._einpassen()

    def resizeEvent(self, e) -> None:
        """Bei neuer Breite anpassen."""
        super().resizeEvent(e)
        self._einpassen()

    def freigeben(self) -> None:
        """Fenster wieder aus der Seite lösen (der Aufrufer liest danach noch Werte aus ihm)."""
        halter = self.sa.takeWidget()
        d = self.dialog
        if halter is not None and d.parentWidget() is halter:
            d.setParent(None)
        if halter is not None:
            halter.deleteLater()


FLACHE_REITER = (                                                             # flach: Reiter ohne Rahmen um die Seite, nur eine Linie unter dem gewählten Reiter (kein Rahmen im Rahmen)
    "QTabWidget::pane { border: none; border-top: 1px solid palette(midlight); padding-top: " f"{ABSTAND_UNTER_REITER}" "px; }"
    "QTabBar::tab { background: transparent; border: none; border-bottom: 2px solid transparent; padding: " f"{PADDING_ZUSATZ_REITER}" "; margin-right: " f"{MARGIN_RECHTS_ZUSATZ_REITER}" "; color: palette(text); }"
    "QTabBar::tab:selected { font-weight: 600; border-bottom: 2px solid palette(highlight); }"
    "QTabBar::tab:hover:!selected { border-bottom: 2px solid palette(midlight); }")


def zusatz_knopf(symbol: str, tipp: str, aktion: Callable | None, name: str = "") -> QToolButton:
    """Ein Knopf der Titelzeile (Zurück, Schließen, Anheften): flach, mit Symbol aus ``icons``."""
    k = werkzeugknopf("standard", symbol=symbol, tooltip=tipp, name=name or tipp)
    k.setAutoRaise(True); k.setFixedSize(*GROESSE_PANELKNOPF)
    if aktion is not None:
        k.clicked.connect(aktion)
    return k


def zusatz_kopf(*teile: QWidget, **wahl) -> QWidget:
    """Die Titelzeile der Seitenleistenfenster samt Linie darunter: ``teile`` von links nach rechts; das erste QLabel/der Titel nimmt den freien Platz.
    Dünne Hülle um ``panel_kopf`` (``panel_rahmen.py``). Gemeinsam benutzt von ``ZusatzPanel`` und dem Bereich „Formatierung“ der Seitenleiste."""
    return panel_kopf(*teile, **wahl)


class ZusatzPanel(QWidget):
    """Die Seite in der Seitenleiste. Unterfenster (``zeige_unter``) legen sich als weitere Seite darüber, mit „← Zurück“."""
    ist_stapel = True

    def __init__(self, titelknopf: Callable | None = None):
        """``titelknopf(fenstertitel)`` liefert für das unterste Fenster statt der Überschrift einen eigenen Titel (Bereichsmenü „▾“) oder None."""
        super().__init__()
        self._titel_fuer, self._titelknopf = titelknopf, None
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)                 # der Inhalt bestimmt nie die Breite der Seitenleiste
        self.setMinimumWidth(0)
        self.setProperty("popupGrenze", True)                                          # Popups aus dieser Seite bleiben in der Seitenleiste (siehe popup_lage.py)
        self.verfuegbar = 360                                                          # Breite für den Inhalt in Pixeln (setzt die Seitenleiste)
        self.verfuegbar_hoehe = 520                                                    # Höhe für den Inhalt in Pixeln (setzt die Seitenleiste)
        v = _spalte("kein", self)
        self.zurueck = zusatz_knopf("arrow-left", "Zurück", self._zurueck)
        self.titel = QLabel(); self.titel.setWordWrap(True)
        f = self.titel.font(); f.setBold(True); f.setPointSizeF(f.pointSizeF() + 1); self.titel.setFont(f)
        zu = zusatz_knopf("x", "Schließen (Esc)", self._schliessen, "Schließen")
        titelplatz = QWidget(); self._titelreihe = _reihe("kein", titelplatz)
        self._titelreihe.addWidget(self.titel, 1)
        v.addWidget(zusatz_kopf(self.zurueck, titelplatz, zu, dehnen=titelplatz))
        self.stapel = QStackedWidget(); v.addWidget(self.stapel, 1)
        eigenschaft(self, reiterart="flach")
        self._seiten: list[tuple[QDialog, Callable | None]] = []
        self.befehlstiefe = 0                       # so viele Befehle liefen schon, als das unterste Fenster aufging (jeder spätere kam von außen)

    # ---- Seiten
    def oeffne(self, d: QDialog, fertig: Callable | None = None) -> None:
        """Dialog als Seite öffnen."""
        d.setWindowFlags(Qt.Widget); d.setModal(False)
        innen = self.verfuegbar - (PANEL_INHALT_RAND[0] + PANEL_INHALT_RAND[2])            # Breite für das Fenster selbst: ohne den Innenrand des Panels
        if hasattr(d, "kompakt_machen"):
            d.kompakt_machen()
        felder_angleichen(d)                                                           # alle Felder gleich hoch (FELDHOEHE)
        d.setMinimumSize(0, 0)
        if hasattr(d, "passe_an"):
            d.passe_an(innen, self.verfuegbar_hoehe)                         # Fenster, die sich an den echten Platz anpassen (Farbraster, Vorschau, volle Höhe)
        alle_flach(d)                                                                  # alle Reiter im Fenster: dieselbe flache Leiste wie überall in der Seitenleiste
        kurze_gruppen_ins_raster(d)                                                    # kurze Ankreuzfelder/Optionen/Knöpfe untereinander → nebeneinander im Raster
        _umbrechen_bis(d, innen, 12)
        seite = _Seite(d)                                                               # stimmt die Breite beim Zeigen nicht, bricht die Seite nach (``_einpassen``)
        self._seiten.append((d, fertig))
        self.stapel.addWidget(seite); self.stapel.setCurrentWidget(seite)
        d.show()
        d.finished.connect(lambda r, d=d: self._beendet(d, r))
        self._kopf_neu()
        d.setFocus(Qt.OtherFocusReason)
        d.focusNextChild()

    def _beendet(self, d: QDialog, ergebnis: int) -> None:
        """Beendete Seite entfernen."""
        i = next((k for k, s in enumerate(self._seiten) if s[0] is d), None)
        if i is None or i == 0:
            return                                                                      # die unterste Seite beendet der Aufrufer (zusatz_ausfuehren)
        _d, fertig = self._seiten.pop(i)
        self.stapel.setCurrentIndex(self.stapel.count() - 2 if self.stapel.count() > 1 else 0)
        for k in range(self.stapel.count()):
            w = self.stapel.widget(k)
            if isinstance(w, _Seite) and w.dialog is d:
                self.stapel.removeWidget(w); w.freigeben(); w.deleteLater(); break
        d.deleteLater()
        self._kopf_neu()
        if ergebnis == QDialog.Accepted and fertig is not None:
            fertig()

    def unter_ausfuehren(self, d: QDialog) -> bool:
        """Ein weiteres Fenster als Seite über die offene legen und warten (wie ``exec``): zum Beispiel „Farben“ aus „Rahmen und Schattierung“."""
        schleife = QEventLoop()
        ergebnis = []
        d.finished.connect(lambda r: (ergebnis.append(r), schleife.quit()))
        self.oeffne(d)
        schleife.exec()
        return bool(ergebnis) and ergebnis[0] == QDialog.Accepted

    def _zurueck(self) -> None:
        """Eine Seite zurück."""
        if len(self._seiten) > 1:
            self._seiten[-1][0].reject()

    def _schliessen(self) -> None:
        """Panel schließen."""
        if self._seiten:
            self._seiten[-1][0].reject()

    def oberste_schliessen(self) -> None:
        """Die oberste Seite schließen, wie der Knopf „Schließen“ der Titelzeile (für den Knopf der Unterfunktion in der Randleiste)."""
        self._schliessen()

    def alle_schliessen(self) -> None:
        """Alle Seiten schließen, die oberste zuerst, jede wie mit „Abbrechen“ (das offene Fenster macht Platz für ein anderes)."""
        for d, _ in reversed(list(self._seiten)):
            d.reject()

    def hat_fenster_wie(self, d: QDialog) -> bool:
        """Ist dieselbe Funktion schon offen (dieselbe Art Fenster mit demselben Titel)?"""
        return any(type(o) is type(d) and o.windowTitle() == d.windowTitle() for o, _ in self._seiten)

    def enthaelt(self, w: QWidget | None) -> bool:
        """Liegt ``w`` in einem der offenen Fenster? Dann ist ein Fenster, das ``w`` als Elter hat, ein Unterfenster von ihnen."""
        return w is not None and (w is self or self.isAncestorOf(w))

    def einzelseite(self) -> bool:
        """Nur das unterste Fenster ist offen (kein Unterfenster darüber)."""
        return len(self._seiten) == 1

    def _kopf_neu(self) -> None:
        """Kopfzeile nachführen."""
        self.zurueck.setVisible(len(self._seiten) > 1)
        self.titel.setText(self._seiten[-1][0].windowTitle() if self._seiten else "")
        self.setAccessibleName(self.titel.text())
        if self._titelknopf is None and self._titel_fuer is not None and len(self._seiten) == 1:
            self._titelknopf = self._titel_fuer(self.titel.text())
            if self._titelknopf is not None:
                self._titelreihe.insertWidget(0, self._titelknopf); self._titelreihe.addStretch(1)
        if self._titelknopf is not None:
            self._titelknopf.setVisible(len(self._seiten) == 1)
        self.titel.setVisible(self._titelknopf is None or len(self._seiten) > 1)

    def raeumen(self) -> None:
        """Alle Seiten entfernen."""
        while self.stapel.count():
            w = self.stapel.widget(0)
            self.stapel.removeWidget(w)
            if isinstance(w, _Seite):
                w.freigeben()
            w.deleteLater()
        self._seiten.clear()


def ausfuehren_in(seite: ZusatzPanel, d: QDialog, vorher: Callable, nachher: Callable) -> bool:
    """``d`` als unterste Seite von ``seite`` zeigen und warten (wie ``d.exec()``). ``vorher()`` zeigt die Seitenleiste, ``nachher()`` stellt sie zurück —
    sofort, wenn ``d`` zugeht, nicht erst, wenn die Warteschleife endet: So ist die Seitenleiste gleich frei für das nächste Fenster."""
    schleife = QEventLoop()
    ergebnis = []

    def beendet(r: int) -> None:
        """Fenster zu: Seite räumen, Seitenleiste zurückstellen, Warten beenden."""
        if ergebnis:
            return
        ergebnis.append(r)
        seite.raeumen()
        d.setParent(None)
        nachher()
        schleife.quit()
    d.finished.connect(beendet)
    vorher()
    seite.oeffne(d)
    schleife.exec()
    return bool(ergebnis) and ergebnis[0] == QDialog.Accepted


def ausfuehren_im_stapel(stapel: QStackedWidget, d: QDialog, breite: int, hoehe: int) -> bool:
    """``d`` als Seite in einem anderen Stapel zeigen und warten (wie ``d.exec()``) — zum Beispiel in der linken Seitenleiste, damit ein
    Unterfenster dort bleibt, wo man arbeitet, und sich nicht die rechte Seitenleiste öffnet. Ist schon eine Seite offen, legt sich ``d`` darüber."""
    offen = getattr(stapel, "_zusatz_seite", None)
    if offen is not None:
        return offen.unter_ausfuehren(d)
    seite = ZusatzPanel()
    seite.verfuegbar, seite.verfuegbar_hoehe = breite, hoehe
    vorher = stapel.currentWidget()
    stapel.addWidget(seite)
    stapel._zusatz_seite = seite

    def zurueck() -> None:
        """Zur vorigen Seite zurückkehren."""
        if vorher is not None:
            stapel.setCurrentWidget(vorher)
        stapel.removeWidget(seite); seite.deleteLater()
        stapel._zusatz_seite = None
    return ausfuehren_in(seite, d, lambda: stapel.setCurrentWidget(seite), zurueck)
