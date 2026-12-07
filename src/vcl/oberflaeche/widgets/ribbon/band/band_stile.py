"""Galerie und Vorschau der Formatvorlagen im Menüband."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe

import json
import os

from PySide6.QtCore import QPropertyAnimation, QRectF, QSize, QTimer, Qt, Signal
from PySide6.QtGui import QAction, QColor, QFont, QIcon, QPainter
from PySide6.QtWidgets import QCheckBox, QFrame, QLabel, QMenu, QScrollArea, QSizePolicy, QStackedWidget, QToolButton, QWidget

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe, GalerieAuswahl
from vcl.oberflaeche.widgets.bausteine.zustaende import tabellen_gitter

from vcl.oberflaeche.widgets.bausteine.abstaende import (FAKTOR_SCHRIFT_VORLAGENKACHEL, SCHRIFT_VORLAGENKACHEL_MAX_PT, SCHRIFT_VORLAGENKACHEL_MIN_PT,
                                                SCHRIFT_VORLAGENKACHEL_VORGABE_PT)
from vcl.oberflaeche.widgets.bausteine.abstaende import BANDSTIL_SPALTENBREITE, BANDSTIL_ZUGABE_BREIT, BANDSTIL_ZUGABE_HOCH, SCHRIFT_BANDSTIL_PT
from vcl.oberflaeche.widgets.bausteine.schrift import SANS
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_DICHT, BREITE_AUFKLAPPPFEIL, BREITE_VORLAGEN_AKTUALISIEREN, ICON_GROSS
from writer.formatierungswerkzeuge.formatvorlagen import definition, ist_eigen, namen
from vcl.oberflaeche.widgets.bausteine.hover import Ueberfahren

STILE_KATALOG = ["Standard", "Überschrift 1", "Überschrift 2", "Überschrift 3", "Überschrift 4", "Überschrift 5", "Überschrift 6", "Überschrift 7", "Überschrift 8", "Überschrift 9", "Titel", "Untertitel", "Zitat", "Kein Abstand"]


def _kacheln(m, aktuell: str | None, mehr: bool) -> None:
    """Je Formatvorlage eine Kachel: in ihrer Schrift und Farbe, mit Hinweis; „Weitere Stile“ aus blendet die selten gebrauchten aus."""
    selten = {f"Überschrift {i}" for i in range(5, 10)}
    for name in STILE_KATALOG + [n for n in namen() if n not in STILE_KATALOG]:
        if not mehr and name in selten and name != aktuell:
            continue
        d = definition(name)
        f = QFont(SANS)
        f.setPointSizeF(min(SCHRIFT_VORLAGENKACHEL_MAX_PT, max(SCHRIFT_VORLAGENKACHEL_MIN_PT, float(d["groesse"] or SCHRIFT_VORLAGENKACHEL_VORGABE_PT) * FAKTOR_SCHRIFT_VORLAGENKACHEL)))
        f.setBold(name.startswith("Überschrift") or name == "Titel" or bool(d["fett"]))
        f.setItalic(name in ("Untertitel", "Zitat") or bool(d["kursiv"]))
        m.kachel(name, name, f, farbe=d["farbe"] or None, aktuell=name == aktuell,
                 tipp=name + (" (eigene Vorlage)" if ist_eigen(name) else ""))


class BandStileBaustein:
    """Stellt die Formatvorlagen-Galerie und ihre Ereignisbehandlung bereit."""

    def _stile(self, spalten: int = 3) -> QWidget:
        """Formatvorlagenkacheln."""
        host = QWidget()
        g = tabellen_gitter(host, abstand=ABSTAND_DICHT)
        self._stile_host, self._stile_gitter, self._stil_knoepfe = host, g, []
        self.stile_aktualisieren()
 # wie in der Vorlage: drei Spalten sichtbar (``"spalten": N`` im Gruppeneintrag nimmt weniger), der Rest wird durchgescrollt
        sa = QScrollArea()
        sa.setObjectName("stileGalerie")
        sa.setWidget(host)
        sa.setWidgetResizable(False)
        sa.setFrameShape(QFrame.NoFrame)
        sa.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        sa.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        host.adjustSize()
        sa.setFixedWidth(spalten * BANDSTIL_SPALTENBREITE + BANDSTIL_ZUGABE_BREIT)
        sa.setFixedHeight(host.sizeHint().height() + BANDSTIL_ZUGABE_HOCH)
        eigenschaft(sa, rolle="transparent")
        pfeil = werkzeugknopf("standard", symbol="klappe", symbolgroesse="klein", symbol_einpassen=True, tooltip="Alle Formatvorlagen",
                              aktion=lambda: self._stile_popup(pfeil))
        pfeil.setFixedWidth(BREITE_AUFKLAPPPFEIL)
        sa.viewport().installEventFilter(self)
        self._stile_scroll = sa
        aussen = QWidget()
        h = _reihe("kein", aussen)
        h.addWidget(sa); h.addWidget(pfeil, 0, Qt.AlignVCenter)
        return aussen

    def _stile_popup(self, unter: QWidget) -> None:
        """Alle Formatvorlagen als Galerie (Pfeil rechts neben der Reihe): Probe in der Vorlage, Name darunter; Überfahren zeigt live."""
        w = self.b.w
        m = GalerieAuswahl(w, titel="Stile")
        e = w.current_editor()
        aktuell = e.aktuelle_formatvorlage() if e is not None else None
        aktuell = "Standard" if aktuell == "Fließtext" else aktuell
        mehr = w.settings.get_bool("ui/stile_mehr", True)
        _kacheln(m, aktuell, mehr)
        m.gewaehlt.connect(self.b.stilAnwenden)
        m.ueberfahren.connect(lambda name: w.vorschau.zeigen(lambda ed: self.b.stilVorschau(name, ed)))
        m.verlassen.connect(w.vorschau.ende)
        m.aktion("Neue Formatvorlage …", lambda: self.b.neueFormatvorlage(), symbole.symbolbild("pinsel", ICON_GROSS))
        m.aktion("Stil löschen", lambda: self.b.formatvorlageLoeschen(aktuell), symbole.symbolbild("radierer", ICON_GROSS),
                 aktiv=bool(aktuell) and ist_eigen(aktuell))
        m.aktion("Formatvorlagen und Formatierung …", lambda: self.b.formatvorlagenBereich(), symbole.symbolbild("pinsel", ICON_GROSS))
        m.aktion("Weitere Stile anzeigen", lambda an: w.settings.set("ui/stile_mehr", an), haken=mehr)

        def kontext(name, pos):
            """Kontextmenü einer Formatvorlage."""
            km = MenueListe(m)
            km.eintrag("Ändern …", lambda: (m.close(), self.b.formatvorlageAendern(name)))
            if ist_eigen(name):
                km.eintrag("Löschen", lambda: (m.close(), self.b.formatvorlageLoeschen(name)))
            km.exec(pos)
        m.kontext.connect(kontext)
        m.aboutToHide.connect(w.vorschau.ende)
        from PySide6.QtCore import QPoint
        m.popup(unter.mapToGlobal(QPoint(-m.sizeHint().width() + unter.width() + 4, unter.height())))

    def stile_aktualisieren(self) -> None:
        """Die Galerie neu füllen — die eingebauten Vorlagen und die selbst angelegten (core/formatvorlagen/zeichen/stile.py)."""
        g = getattr(self, "_stile_gitter", None)
        if g is None:                                          # keine Galerie im Band (Start zeigt die Arbeitsleiste); die Auswahl füllt sich beim Öffnen selbst
            return
        alt = {id(k) for k in self._stil_knoepfe}
        self.knoepfe = [e for e in self.knoepfe if id(e[0]) not in alt]
        for k in self._stil_knoepfe:
            g.removeWidget(k); k.hide(); k.setParent(None); k.deleteLater()
        self._stil_knoepfe = []
        for i, name in enumerate(STILE_KATALOG + [n for n in namen() if n not in STILE_KATALOG]):
            d = definition(name)
            k = werkzeugknopf("band_stil", f"Aa\n{name}")
            f = k.font()
            f.setPointSizeF(SCHRIFT_BANDSTIL_PT)
            if name.startswith("Überschrift") or name == "Titel" or (ist_eigen(name) and d["fett"]):
                f.setBold(True)
            if name in ("Untertitel", "Zitat") or (ist_eigen(name) and d["kursiv"]):
                f.setItalic(True)
            k.setFont(f)
            k.setFixedWidth(BREITE_VORLAGEN_AKTUALISIEREN)
            k.setToolTip(name + (" (eigene Vorlage)" if ist_eigen(name) else ""))
            k.clicked.connect(lambda _=False, n=name: self.b.stilAnwenden(n))
            k.setAccessibleName(f"Aa\n{name}")
            fl = Ueberfahren(self.b.w.vorschau, lambda e, n=name: self.b.stilVorschau(n, e))
            k.installEventFilter(fl)
            k._ueberfahren = fl                                  # am Knopf festhalten, sonst räumt Python den Filter ab
            g.addWidget(k, i % 2, i // 2)
            self.knoepfe.append((k, None, True))
            self._stil_knoepfe.append(k)
        self._stile_host.adjustSize()

    def eventFilter(self, obj, ev):
        """Fängt Ereignisse der überwachten Objekte ab."""
        from PySide6.QtCore import QEvent
        sa = getattr(self, "_stile_scroll", None)
        if sa is not None and obj is sa.viewport() and ev.type() == QEvent.Wheel:
            sa.horizontalScrollBar().setValue(sa.horizontalScrollBar().value() - ev.angleDelta().y() // 2)
            return True
        return super().eventFilter(obj, ev)

