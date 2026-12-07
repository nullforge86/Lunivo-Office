"""Fenster „Kopf- und Fußzeile“ (Optionen, Seitenleistenfenster) nach der Vorlage: unterschiedliche Seiten, Kopfzeilenlinie, Verknüpfung mit dem
vorherigen Abschnitt und die Seitenzahl in Kopf- bzw. Fußzeile. Nur Darstellung; die Werte kommen und gehen als Datensatz des Frameworks."""
from __future__ import annotations

from dataclasses import replace

from PySide6.QtWidgets import QComboBox, QDialog, QWidget

from writer.funktionen.kopffuss import blatttexte as T
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, UmbruchSchalter, abschnittstitel, ausfuehren, spalte


class _Fenster(PanelFaehig, QDialog):
    """Fenster der Kopf- und Fußzeilenoptionen."""
    pass


def _haken(text: str, an: bool, aktiv: bool = True) -> UmbruchSchalter:
    """Haken mit Umbruch."""
    h = UmbruchSchalter(text)
    h.setChecked(an)
    h.setEnabled(aktiv)
    return h


def _seitenzahl_wahl(zeile: str, ausrichtung: str) -> QComboBox:
    """Auswahlfeld der Seitenzahlposition."""
    wahl = QComboBox()
    wahl.addItem(T.OPTIONEN_SEITENZAHL_KEINE, "")
    for wert, name in T.OPTIONEN_LAGEN:
        wahl.addItem(f"{zeile}-{name}", wert)
    if ausrichtung and wahl.findData(ausrichtung) < 0:        # eine Lage, die die Liste nicht nennt, bleibt erhalten
        wahl.addItem(zeile, ausrichtung)
    wahl.setCurrentIndex(wahl.findData(ausrichtung))
    return wahl


def optionen_fragen(eltern, optionen) -> tuple | None:
    """Zeigt das Fenster; gibt (neue Optionen, „Seite einrichten“ gewünscht) zurück oder ``None``, wenn es abgebrochen wurde."""
    d = _Fenster(eltern)
    d.setWindowTitle(T.OPTIONEN_TITEL)
    v = spalte("fenster", d)
    erste = _haken(T.OPTIONEN_ERSTE, optionen.erste_seite_anders)
    gerade = _haken(T.OPTIONEN_GERADE, optionen.gerade_ungerade)
    linie_ungerade = _haken(T.OPTIONEN_LINIE_UNGERADE, optionen.linie_ungerade)
    linie_gerade = _haken(T.OPTIONEN_LINIE_GERADE, optionen.linie_gerade, optionen.gerade_ungerade)
    linie_erste = _haken(T.OPTIONEN_LINIE_ERSTE, optionen.linie_erste, optionen.erste_seite_anders)
    gerade.toggled.connect(linie_gerade.setEnabled)
    erste.toggled.connect(linie_erste.setEnabled)
    kopf_verknuepft = _haken(T.OPTIONEN_KOPF_VERKNUEPFT, optionen.kopf_verknuepft, optionen.verknuepfung_moeglich)
    fuss_verknuepft = _haken(T.OPTIONEN_FUSS_VERKNUEPFT, optionen.fuss_verknuepft, optionen.verknuepfung_moeglich)
    kopf_zahl = _seitenzahl_wahl(T.ZONENNAMEN["kopf"], optionen.kopf_seitenzahl)
    fuss_zahl = _seitenzahl_wahl(T.ZONENNAMEN["fuss"], optionen.fuss_seitenzahl)
    feld = QWidget()
    gitter = FormularGitter(feld)
    gitter.einspaltig = True
    gitter.kurz_gruppen = False
    for titel, haken in ((T.OPTIONEN_SEITEN, (erste, gerade)), (T.OPTIONEN_ANZEIGEN, (linie_ungerade, linie_gerade, linie_erste)),
                         (T.OPTIONEN_VORHERIGE, (kopf_verknuepft, fuss_verknuepft))):
        gitter.breit(abschnittstitel(titel))
        for h in haken:
            gitter.breit(h)
    gitter.breit(abschnittstitel(T.OPTIONEN_SEITENZAHL))
    gitter.zeile(T.ZONENNAMEN["kopf"], kopf_zahl)
    gitter.zeile(T.ZONENNAMEN["fuss"], fuss_zahl)
    v.addWidget(feld)
    einrichten = []
    seite = knopf_knopf("standard", T.OPTIONEN_EINRICHTEN)
    seite.setAutoDefault(False)                              # die Eingabetaste bestätigt, sie öffnet nicht „Seite einrichten“
    seite.clicked.connect(lambda: (einrichten.append(True), d.accept()))
    v.addWidget(seite)
    v.addStretch(1)
    fussleiste(d, v, ok_text=T.OPTIONEN_BESTAETIGEN, abbrechen_text=T.OPTIONEN_ABBRECHEN)
    if not ausfuehren(d):
        return None
    neu = replace(optionen, erste_seite_anders=erste.isChecked(), gerade_ungerade=gerade.isChecked(), linie_ungerade=linie_ungerade.isChecked(),
                  linie_gerade=linie_gerade.isChecked(), linie_erste=linie_erste.isChecked(), kopf_verknuepft=kopf_verknuepft.isChecked(),
                  fuss_verknuepft=fuss_verknuepft.isChecked(), kopf_seitenzahl=kopf_zahl.currentData(), fuss_seitenzahl=fuss_zahl.currentData())
    return neu, bool(einrichten)
