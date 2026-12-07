"""Fenster „Ausrichtungstabstopp“ (Seitenleistenfenster) nach der Vorlage: Ausrichtung, Bezug und Füllzeichen. Nur Darstellung."""
from __future__ import annotations

from PySide6.QtWidgets import QButtonGroup, QComboBox, QDialog, QWidget

from writer.anbindung import fuell
from writer.funktionen.kopffuss import blatttexte as T
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, ausfuehren, spalte


class _Fenster(PanelFaehig, QDialog):
    """Fenster für den Ausrichtungstabstopp."""
    pass


def _gruppe(eltern: QDialog, eintraege, vorgabe: str) -> tuple:
    """(Gruppe, Optionsfelder) zu den (Wert, Beschriftung)-Paaren; der Wert steht am Feld."""
    gruppe = QButtonGroup(eltern)
    felder = []
    for wert, text in eintraege:
        feld = option_option("standard", text, an=wert == vorgabe, gruppe=gruppe)
        feld.setProperty("wert", wert)
        felder.append(feld)
    return gruppe, felder


def tabstopp_fragen(eltern) -> tuple[str, str, str] | None:
    """Zeigt das Fenster; gibt (Ausrichtung, Bezug, Füllung) zurück oder ``None``, wenn es abgebrochen wurde."""
    d = _Fenster(eltern)
    d.setWindowTitle(T.TABSTOPP_TITEL)
    v = spalte("fenster", d)
    ausrichtung, ausrichtungen = _gruppe(d, T.TABSTOPP_AUSRICHTUNGEN, T.TABSTOPP_VORGABE)
    arten = [(docx, "&" + name) for name, _zeichen, docx in fuell().values()]            # dieselben Füllzeichen wie im Fenster „Tabstopps“
    fuellung, fuellungen = _gruppe(d, arten, T.TABSTOPP_FUELLUNG_VORGABE)
    bezug = QComboBox()
    for wert, text in T.TABSTOPP_BEZUEGE:
        bezug.addItem(text, wert)
    feld = QWidget()
    gitter = FormularGitter(feld)
    gitter.einspaltig = True
    gitter.breit(abschnittstitel(T.TABSTOPP_AUSRICHTUNG))
    gitter.nebeneinander(*ausrichtungen)
    gitter.zeile(T.TABSTOPP_BEZUG, bezug)
    gitter.breit(abschnittstitel(T.TABSTOPP_FUELLUNG))
    spalten = T.TABSTOPP_FUELLUNG_SPALTEN
    for anfang in range(0, len(fuellungen), spalten):
        gitter.nebeneinander(*fuellungen[anfang:anfang + spalten], spalten=spalten)
    v.addWidget(feld)
    v.addStretch(1)
    fussleiste(d, v, ok_text=T.OPTIONEN_BESTAETIGEN, abbrechen_text=T.OPTIONEN_ABBRECHEN)
    if not ausfuehren(d):
        return None
    return ausrichtung.checkedButton().property("wert"), bezug.currentData(), fuellung.checkedButton().property("wert")
