"""Startseite — Darstellung der Dokumente: Zeilen, Kacheln, Spaltenkopf und Gruppen."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QSizePolicy, QWidget

from dashboard.funktionen import ALLE, datumstext, gruppieren
from dashboard.werte import Dokumenteintrag
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL, HOEHE_KNOPF, ICON_KACHEL_GROSS, ICON_LISTENZEILE
from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.symbole import blatt_symbol, datei_symbol
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout, reihe as _reihe, spalte as _spalte

from .backstage_start_ereignisse import dokument_verbinden
from .backstage_start_klappen import dokumentmenue


def _marke(text: str, rollenname: str = "") -> QLabel:
    """Beschriftung, die Mausklicks an den Knopf darunter weitergibt."""
    marke = QLabel(text)
    if rollenname:
        rolle(marke, rollenname)
    marke.setAttribute(Qt.WA_TransparentForMouseEvents)
    return marke


def _symbol(e: Dokumenteintrag) -> QIcon:
    """Das Blatt der Anwendung, für andere Dateien das Dateisymbol."""
    return datei_symbol(e.pfad) if e.art == ALLE else blatt_symbol(e.art)


def _stand(e: Dokumenteintrag) -> str:
    """Änderungsdatum oder „Nicht verfügbar“."""
    return datumstext(e.geaendert) if e.vorhanden else _t("dashboard.nicht_verfuegbar")


def _zeile(seite, e: Dokumenteintrag) -> QWidget:
    """Eine Listenzeile: Blatt, Name, Datum und ⋮ für die Dokumentaktionen."""
    k = knopf("listenzeile", rolle="listenzeile", hand=True, name=e.name, tooltip=e.pfad, umschaltbar=True,
              an=e.pfad == seite._gewaehlter_pfad, aktion=lambda: seite._waehlen(e.pfad))
    dokument_verbinden(seite, k, e)
    innen = _reihe("listenzeile", k)
    bild = _marke("")
    bild.setPixmap(_symbol(e).pixmap(QSize(ICON_LISTENZEILE, ICON_LISTENZEILE)))
    innen.addWidget(bild)
    name = _marke((_t("dashboard.favorit.marke") if e.favorit else "") + e.name, "" if e.vorhanden else "nebentext")
    name.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)        # ein langer Name bestimmt die Breite nicht mit; er endet vor dem Datum
    innen.addWidget(name, 1)
    innen.addWidget(_marke(_stand(e), "nebentext"), 0, Qt.AlignRight | Qt.AlignVCenter)
    mehr = werkzeugknopf("symbol", _t("dashboard.mehr.zeichen"), objektname="bsKlein", tooltip=_t("dashboard.mehr"), hand=True)
    mehr.clicked.connect(lambda: dokumentmenue(seite, e, mehr.mapToGlobal(mehr.rect().bottomLeft())))
    innen.addWidget(mehr)
    return k


def _kachel(seite, e: Dokumenteintrag) -> QWidget:
    """Ein Dokument in der Kachelansicht: Symbol, Name (in der Mitte gekürzt) und Datum."""
    k = werkzeugknopf("kachel_dokument", symbolbild=_symbol(e), bildgroesse=QSize(ICON_KACHEL_GROSS, ICON_KACHEL_GROSS), rolle="kachel", flach=False,
                      hand=True, name=e.name, tooltip=e.pfad, umschaltbar=True, an=e.pfad == seite._gewaehlter_pfad,
                      aktion=lambda: seite._waehlen(e.pfad))
    schrift = k.fontMetrics()
    k.setText(schrift.elidedText(e.name, Qt.ElideMiddle, k.maximumWidth() - schrift.height()) + "\n" + _stand(e))
    dokument_verbinden(seite, k, e)
    return k


def _spaltenkopf() -> QWidget:
    """„NAME … GEÄNDERT“; „GEÄNDERT“ steht rechtsbündig über den Daten, der Platz des ⋮ bleibt frei."""
    halter = QWidget()
    zeile = _reihe("listenzeile", halter)
    zeile.addWidget(_marke(_t("dashboard.spalte.name"), "abschnitt"), 1)
    zeile.addWidget(_marke(_t("dashboard.spalte.datum"), "abschnitt"), 0, Qt.AlignRight | Qt.AlignVCenter)
    zeile.addSpacing(HOEHE_KNOPF)
    return halter


def dokumentliste(seite, eintraege: tuple[Dokumenteintrag, ...]) -> QWidget:
    """Liste oder Kacheln; bei Sortierung nach Datum mit den Überschriften „Heute / Gestern / Älter“."""
    kacheln = seite._ansicht() == "kacheln"
    flaeche = QWidget()
    v = _spalte("eng", flaeche)
    if not kacheln:
        v.addWidget(_spaltenkopf())
    gruppen = gruppieren(eintraege) if seite._sortierung() == "datum" else (("", eintraege),)
    for name, teil in gruppen:
        if name:
            v.addWidget(_marke(_t("dashboard.gruppe." + name), "abschnitt"))
        if kacheln:
            halter = QWidget()
            fluss = FlussLayout(ABSTAND_MITTEL, links=True)
            halter.setLayout(fluss)
            for e in teil:
                fluss.addWidget(_kachel(seite, e))
            v.addWidget(halter)
        else:
            for e in teil:
                v.addWidget(_zeile(seite, e))
    return flaeche
