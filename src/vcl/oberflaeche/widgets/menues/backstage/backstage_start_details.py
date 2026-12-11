"""Startseite — Inspektor „Dokumentdetails“: Vorschau, Angaben und Aktionen zum gewählten Dokument. Breite und Lage bestimmt die ``Arbeitsflaeche``."""
from __future__ import annotations

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage
from PySide6.QtWidgets import QLabel, QSizePolicy, QWidget

from dashboard.anbindung import angaben
from dashboard.funktionen import datumstext, groessentext, tagtext
from dashboard.hauptfenster import detailknoepfe
from dashboard.werte import Angaben, Dokumenteintrag
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK, BREITE_SEITENVORSCHAU
from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, knopf_knopf as knopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import Seitenvorschau, reihe as _reihe, spalte as _spalte


def _zeile(text: str, rollenname: str = "nebentext") -> QLabel:
    """Umbrechende, markierbare Textzeile des Inspektors. Wie jeder Umbruchtext (``zustaende/schmal``) bestimmt sie die Breite nicht mit:
    ein langer Name ohne Leerzeichen darf den Inspektor nicht breiter machen als die Arbeitsfläche ihn vorsieht."""
    marke = QLabel(text)
    rolle(marke, rollenname)
    marke.setWordWrap(True)
    marke.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
    marke.setTextInteractionFlags(Qt.TextSelectableByMouse)
    marke.setToolTip(text)
    return marke


def _angabe(stichwort: str, wert: str) -> QLabel:
    """„Stichwort: Wert“."""
    return _zeile(f"{_t(stichwort)}: {wert}")


def _fuellen(vorschau: Seitenvorschau, seiten: QLabel, erstellt: QLabel, a: Angaben) -> None:
    """Bild, Seitenzahl und Erstellungsdatum nachtragen."""
    if a.bild:
        vorschau.bild_setzen(QImage(a.bild, a.breite, a.hoehe, QImage.Format_RGBA8888).copy())
    seiten.setText(f"{_t('dashboard.details.seiten')}: {a.seiten}")
    seiten.setVisible(a.seiten is not None)
    erstellt.setText(f"{_t('dashboard.details.erstellt')}: {tagtext(a.erstellt)}")
    erstellt.setVisible(bool(a.erstellt))


def _kopf(seite):
    """Überschrift mit dem Knopf zum Ausblenden."""
    kopf = _reihe("standard")
    kopf.addWidget(_zeile(_t("dashboard.details.titel"), "betont"), 1)
    kopf.addWidget(werkzeugknopf("symbol", symbol="x", symbolgroesse="klein", objektname="bsKlein", hand=True,
                                 tooltip=_t("dashboard.details.schliessen"), aktion=lambda: seite._waehlen(None)))
    return kopf


def _knoepfe(seite, e: Dokumenteintrag, v) -> None:
    """„Öffnen“, „Ordner anzeigen“ (aus ``daten/dashboard.json``) und der Favorit."""
    aktionen = {"oeffnen": seite._dokument_oeffnen, "ordner": seite._ordner_zeigen}
    for k in detailknoepfe():
        knopf_ = knopf_aus_daten(k, lambda tun=aktionen[k["aktion"]]: tun(e.pfad))
        knopf_.setEnabled(e.vorhanden)
        v.addWidget(knopf_)
    v.addWidget(knopf("standard", _t("dashboard.favorit.entfernen" if e.favorit else "dashboard.favorit.setzen"), rolle="link", hand=True,
                      aktion=lambda: seite._favorit_umschalten(e.pfad, not e.favorit)))


def details_leiste(seite, e: Dokumenteintrag) -> QWidget:
    """Inhalt des Inspektors zu ``e``; ``seite`` stellt die Aktionen."""
    leiste = QWidget()
    v = _spalte("inspektor", leiste)
    v.addLayout(_kopf(seite))
    vorschau = Seitenvorschau()
    v.addWidget(vorschau, 0, Qt.AlignHCenter)
    v.addSpacing(ABSTAND_BLOCK)
    v.addWidget(_zeile(e.name, "betont"))
    v.addWidget(_zeile(_t("dashboard.art." + e.art)))
    seiten, erstellt = _zeile(""), _zeile("")
    seiten.hide()
    erstellt.hide()
    if e.vorhanden:
        v.addWidget(_zeile(f"{e.ordner} · {groessentext(e.bytes)}"))
        v.addWidget(_angabe("dashboard.details.geaendert", datumstext(e.geaendert)))
    else:
        v.addWidget(_zeile(_t("dashboard.details.fehlt")))
        vorschau.hinweis_setzen(_t("dashboard.nicht_verfuegbar"))
    v.addWidget(seiten)
    v.addWidget(erstellt)
    v.addWidget(_zeile(e.pfad))
    v.addSpacing(ABSTAND_BLOCK)
    _knoepfe(seite, e, v)
    v.addStretch(1)
    if e.vorhanden:
        # erst zeichnen, dann die Datei setzen: die Auswahl erscheint sofort; ``vorschau`` als Bezug verwirft den Auftrag mit dem Inspektor
        QTimer.singleShot(0, vorschau, lambda: _fuellen(vorschau, seiten, erstellt, angaben(e.pfad, BREITE_SEITENVORSCHAU)))
    return leiste
