"""Galerie und Vorschau der Formatvorlagen im Menüband."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe

import json
import os

from PySide6.QtCore import QPropertyAnimation, QRectF, QSize, QTimer, Qt, Signal
from PySide6.QtGui import QAction, QColor, QFont, QIcon, QPainter
from PySide6.QtWidgets import QCheckBox, QFrame, QLabel, QMenu, QScrollArea, QSizePolicy, QStackedWidget, QToolButton, QWidget

from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, GalerieAuswahl, menue_aus_daten
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import tabellen_gitter

from vcl.oberflaeche.widgets.bausteine.abstaende import (FAKTOR_SCHRIFT_VORLAGENKACHEL, SCHRIFT_VORLAGENKACHEL_MAX_PT, SCHRIFT_VORLAGENKACHEL_MIN_PT,
                                                SCHRIFT_VORLAGENKACHEL_VORGABE_PT)
from vcl.oberflaeche.widgets.bausteine.abstaende import BANDSTIL_SPALTENBREITE, BANDSTIL_ZUGABE_BREIT, BANDSTIL_ZUGABE_HOCH, SCHRIFT_BANDSTIL_PT
from vcl.oberflaeche.widgets.bausteine.schrift import SANS
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_DICHT, BREITE_AUFKLAPPPFEIL, BREITE_VORLAGEN_AKTUALISIEREN
from writer.formatierungswerkzeuge.formatvorlagen import definition, ist_eigen, namen
from writer.werkzeugleisten.reiter import STILE_KATALOG
from vcl.oberflaeche.widgets.bausteine.hover import Ueberfahren

def _daten() -> dict:
    """Gliederung der Stil-Klappe: Titel, Zeilen, Kontextmenü und Namensregeln (``ressourcen/daten/stile.json``)."""
    return lade("stile")


def _hervorhebung(name: str) -> tuple[bool, bool]:
    """(fett, kursiv) einer eingebauten Vorlage nach den Namensregeln der Daten."""
    d = _daten()
    return name in d["fett"] or any(name.startswith(a) for a in d["fett_anfang"]), name in d["kursiv"]


def _tipp(name: str) -> str:
    """Hinweis einer Kachel: der Name, bei eigenen Vorlagen mit Zusatz."""
    return _t("stile.eigene_vorlage_0").format(name) if ist_eigen(name) else name


def _kacheln(m, aktuell: str | None, mehr: bool) -> None:
    """Je Formatvorlage eine Kachel: in ihrer Schrift und Farbe, mit Hinweis; „Weitere Stile“ aus blendet die selten gebrauchten aus."""
    selten = set(_daten()["selten"])
    for name in STILE_KATALOG + [n for n in namen() if n not in STILE_KATALOG]:
        if not mehr and name in selten and name != aktuell:
            continue
        d = definition(name)
        fett, kursiv = _hervorhebung(name)
        f = QFont(SANS)
        f.setPointSizeF(min(SCHRIFT_VORLAGENKACHEL_MAX_PT, max(SCHRIFT_VORLAGENKACHEL_MIN_PT, float(d["groesse"] or SCHRIFT_VORLAGENKACHEL_VORGABE_PT) * FAKTOR_SCHRIFT_VORLAGENKACHEL)))
        f.setBold(fett or bool(d["fett"]))
        f.setItalic(kursiv or bool(d["kursiv"]))
        m.kachel(name, name, f, farbe=d["farbe"] or None, aktuell=name == aktuell, tipp=_tipp(name))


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
        pfeil = werkzeugknopf("standard", symbol="klappe", symbolgroesse="klein", symbol_einpassen=True, tooltip=_t("stile.alle_formatvorlagen"),
                              aktion=lambda: self._stile_popup(sa))           # die Klappe hängt unter der Galerie (Anker), nicht am Pfeil
        pfeil.setFixedWidth(BREITE_AUFKLAPPPFEIL)
        sa.viewport().installEventFilter(self)
        self._stile_scroll = sa
        aussen = QWidget()
        h = _reihe("kein", aussen)
        h.addWidget(sa); h.addWidget(pfeil, 0, Qt.AlignVCenter)
        return aussen

    def _stile_popup(self, unter: QWidget) -> None:
        """Alle Formatvorlagen als Galerie wie in WPS: jede Kachel zeigt ihren Namen in der Vorlage, darunter Neu, Löschen und „Weitere Stile“; Überfahren zeigt live."""
        w = self.b.w
        daten = _daten()
        m = GalerieAuswahl(w, titel=_t(daten["titel"]))
        e = w.current_editor()
        aktuell = e.aktuelle_formatvorlage() if e is not None else None
        aktuell = "Standard" if aktuell == "Fließtext" else aktuell
        mehr = w.settings.get_bool("ui/stile_mehr", True)
        _kacheln(m, aktuell, mehr)
        m.gewaehlt.connect(self.b.stilAnwenden)
        m.ueberfahren.connect(lambda name: w.vorschau.zeigen(lambda ed: self.b.stilVorschau(name, ed)))
        m.verlassen.connect(w.vorschau.ende)
        m.zeilen_aus_daten(daten["zeilen"], MenueAnschluss({"neu": lambda: self.b.neueFormatvorlage(),
                                                            "loeschen": lambda: self.b.formatvorlageLoeschen(aktuell),
                                                            "mehr": lambda an: w.settings.set("ui/stile_mehr", an)},
                                                           {"mehr": lambda: mehr}))

        def kontext(name, pos):
            """Kontextmenü einer Formatvorlage (Zeilen aus den Daten)."""
            km = MenueListe(m)
            menue_aus_daten(km, daten["kontext"], MenueAnschluss({"aendern": lambda: (m.close(), self.b.formatvorlageAendern(name)),
                                                                  "loeschen": lambda: (m.close(), self.b.formatvorlageLoeschen(name))}))
            km.exec(pos)
        m.kontext.connect(kontext)
        m.aboutToHide.connect(w.vorschau.ende)
        m.popup_anker(unter)                                   # Lage bestimmt der Baustein (PopupVerhalten): unter dem Anker, im Fenster gehalten
        m.popup(unter.mapToGlobal(unter.rect().bottomLeft()))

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
            k = werkzeugknopf("band_stil", _t("stile.band_probe_0").format(name))
            f = k.font()
            f.setPointSizeF(SCHRIFT_BANDSTIL_PT)
            fett, kursiv = _hervorhebung(name)
            if fett or (ist_eigen(name) and d["fett"]):
                f.setBold(True)
            if kursiv or (ist_eigen(name) and d["kursiv"]):
                f.setItalic(True)
            k.setFont(f)
            k.setFixedWidth(BREITE_VORLAGEN_AKTUALISIEREN)
            k.setToolTip(_tipp(name))
            k.clicked.connect(lambda _=False, n=name: self.b.stilAnwenden(n))
            k.setAccessibleName(_t("stile.band_probe_0").format(name))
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

