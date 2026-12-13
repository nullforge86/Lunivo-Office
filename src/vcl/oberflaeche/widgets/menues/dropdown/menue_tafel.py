"""Das ☰ Menü: links die Datei-Befehle, rechts der Inhalt (zuletzt verwendete Dateien oder die Punkte eines Untermenüs)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

import os
from datetime import datetime

from PySide6.QtCore import QPoint, QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QToolButton, QWidget

from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
from vcl.oberflaeche.widgets.bausteine.schrift import md_escape, md_label, text_label
from vcl.oberflaeche.widgets.bausteine.symbole import datei_symbol
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KEIN, ABSTAND_BLOCK, BREITE_MENUETAFEL, BREITE_NAVIGATION_OPTIONEN, ICON_KNOPF_GROSS, ICON_MITTEL, RAND_PANEL_KLEIN
from vcl.oberflaeche.widgets.menues.dropdown.zeile import dropdown_zeile
from vcl.oberflaeche.widgets.menues.dropdown.popup_lage import PopupVerhalten


# Symbolnamen aus dem zentralen Lucide-Katalog.
_MENUE_SYMBOLE = {
    "Neu": "file-plus", "Neu aus Vorlage": "files", "Öffnen": "folder-open", "Speichern": "save",
    "Speichern unter": "file-plus", "Drucken": "printer", "Druckvorschau": "panels-top-left",
    "Druckereinstellungen": "settings-2", "Dokumenteigenschaften": "info", "Umbenennen": "file-pen",
    "Schließen": "x", "Hilfe": "circle-question-mark", "Optionen": "settings", "Beenden": "log-out",
    "Vorlagenordner": "folder-open", "Zuletzt geöffnet": "clock-arrow-up", "Zitate und Literatur": "quote",
}


def _menue_symbol(name: str) -> QIcon:
    """Symbol zum Menünamen."""
    if name == "Als PDF exportieren":
        return datei_symbol(".pdf")
    return symbole.symbolbild(_MENUE_SYMBOLE.get(name, "file"), ICON_MITTEL)


def _datum(pfad: str) -> str:
    """Änderungsdatum der Datei für die Liste „Zuletzt verwendet“ (leer, wenn es sie nicht mehr gibt)."""
    try:
        return datetime.fromtimestamp(os.path.getmtime(pfad)).strftime("%d.%m. %H:%M")
    except OSError:
        return "nicht mehr da"


class MenueTafel(PopupVerhalten, QFrame):
    """Zweispaltige Menütafel."""
    def __init__(self, punkte: list, befehle, fenster):
        """Baut MenueTafel auf."""
        super().__init__(fenster, Qt.Popup)
        self.setFrameShape(QFrame.StyledPanel); self.setProperty("dropdownFenster", True)
        self.punkte, self.b, self.w = punkte, befehle, fenster
        h = _reihe("panel", self)
        self.links = _spalte("kein")
        host = QWidget()
        host.setLayout(self.links)
        host.setFixedWidth(BREITE_NAVIGATION_OPTIONEN)
        h.addWidget(host)
        self.rechts = _spalte("standard")
        self.rechts.setAlignment(Qt.AlignTop)
        rh = QWidget()
        rh.setLayout(self.rechts)
        rh.setFixedWidth(BREITE_MENUETAFEL)
        h.addWidget(rh)
        for p in punkte:
            if p.get("trenner"):
                s = trennlinie(tief=True)
                self.links.addWidget(s)
                continue
            name = p["name"]
            taste = p.get("taste", "")
            b = knopf("standard", name)
            sym = _menue_symbol(name)
            if not sym.isNull():
                b.setIcon(sym); b.setIconSize(QSize(ICON_MITTEL, ICON_MITTEL))
            b.setFlat(True)
            dropdown_zeile(b)
            if taste:
                b.setToolTip(taste)
            ok = bool(p.get("unter")) or name in ("Optionen", "Zuletzt geöffnet") or (p.get("tun") and self.b.hat(p["tun"]))
            if p.get("tun") and not self.b.hat(p["tun"]) and name != "Optionen":
                ok = False
            b.setEnabled(bool(ok))
            if not ok:
                b.setToolTip(f"{name} — in der nativen Fassung noch nicht umgesetzt")
            b.clicked.connect(lambda _=False, pp=p: self._klick(pp))
            b.installEventFilter(self)
            b._punkt = p
            self.links.addWidget(b)
        self.links.addStretch(1)
        self._zeige_zuletzt()

    def eventFilter(self, obj, ev):
        """Fängt Ereignisse der überwachten Objekte ab."""
        from PySide6.QtCore import QEvent
        if ev.type() == QEvent.Enter and hasattr(obj, "_punkt"):
            p = obj._punkt
            if p.get("unter"):
                self._zeige_unter(p)
            elif p["name"] == "Zuletzt geöffnet" or not p.get("tun"):
                self._zeige_zuletzt()
            else:
                self._zeige_zuletzt()
        return super().eventFilter(obj, ev)

    def _leeren(self):
        """Rechte Spalte leeren."""
        while self.rechts.count():
            it = self.rechts.takeAt(0)
            if it.widget():
                it.widget().deleteLater()

    def _zeige_zuletzt(self):
        """Zuletzt geöffnete Dateien zeigen."""
        self._leeren()
        kopf = _reihe("standard")
        t = text_label("Zuletzt verwendete Dokumente", fett=True, umbruch=False)
        kopf.addWidget(t)
        kopf.addStretch(1)
        r = werkzeugknopf("standard", "↻", tooltip="Liste neu holen")
        r.clicked.connect(self._zeige_zuletzt)
        kopf.addWidget(r)
        kw = QWidget(); kw.setLayout(kopf)
        self.rechts.addWidget(kw)
        items = self.w.settings.recent()
        if not items:
            self.rechts.addWidget(QLabel("Noch keine Dokumente geöffnet."))
        for pfad in items[:10]:
            z = _reihe("standard")
            b = knopf("standard", f"{os.path.basename(pfad)}\n{os.path.dirname(pfad)}")
            b.setIcon(datei_symbol(pfad)); b.setIconSize(QSize(ICON_KNOPF_GROSS, ICON_KNOPF_GROSS))
            b.setFlat(True)
            dropdown_zeile(b, hinweis=True)
            b.clicked.connect(lambda _=False, p=pfad: (self.close(), self.b.zuletztOeffnen(p)))
            x = werkzeugknopf("standard", "×", tooltip="Aus der Liste nehmen — die Datei bleibt liegen")
            x.clicked.connect(lambda _=False, p=pfad: (self.b.zuletztEntfernen(p), self._zeige_zuletzt()))
            datum = text_label(_datum(pfad), umbruch=False)
            hinweis_stil(datum, klein=True)
            z.addWidget(b, 1); z.addWidget(datum); z.addWidget(x)
            zw = QWidget(); zw.setLayout(z)
            self.rechts.addWidget(zw)

    def _zeige_unter(self, p: dict):
        """Unterpunkte zeigen."""
        self._leeren()
        self.rechts.addWidget(text_label(p["name"], fett=True, umbruch=False))
        for u in p["unter"]:
            if u.get("trenner"):
                continue
            b = knopf("standard", u["name"])
            if u.get("datei"):                                     # passendes, lokal gebündeltes Dateiformat-SVG
                b.setIcon(datei_symbol(u["datei"])); b.setIconSize(QSize(ICON_KNOPF_GROSS, ICON_KNOPF_GROSS))
            b.setFlat(True)
            dropdown_zeile(b)
            ok = bool(u.get("tun")) and self.b.hat(u["tun"])
            b.setEnabled(ok)
            if not ok:
                b.setToolTip(f"{u['name']} — in der nativen Fassung noch nicht umgesetzt")
            b.clicked.connect(lambda _=False, t=u.get("tun"): (self.close(), self.b.tun(t)))
            self.rechts.addWidget(b)

    def _klick(self, p: dict):
        """Menüpunkt ausführen."""
        if p.get("unter"):
            self._zeige_unter(p)
            return
        self.close()
        if p["name"] == "Optionen":
            self.b.optionen()
        elif p.get("tun") and self.b.hat(p["tun"]):
            self.b.tun(p["tun"])

    def zeigen_unter(self, widget):
        """Tafel unter dem Widget öffnen."""
        self.adjustSize()
        self.move(widget.mapToGlobal(QPoint(0, widget.height())))
        self.show()
