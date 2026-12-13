"""Fenster „Zeilennummer-Optionen“ (Seitenlayout ▸ Zeilennummern ▸ Zeilennummerierungs-Einstellungen …) wie in der Vorlage: oben „Zeilennummern
hinzufügen“, darunter „Beginnen mit“ und „Zählintervall“ nebeneinander, der Abstand zum Text (ganz unten „Automatisch“) und der Neubeginn der
Nummerierung als Optionen. Die Felder gelten nur mit eingeschalteten Zeilennummern. Neubeginn-Arten und Feldgrenzen kommen vom Aufrufer aus
``writer/werkzeugleisten/seitenlayout/werte.py``."""
from __future__ import annotations

from PySide6.QtWidgets import QButtonGroup, QDialog, QLabel, QSpinBox

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_ZEILENNUMMERN_DIALOG
from vcl.oberflaeche.widgets.bausteine.felder import spin
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, option_option as option
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, reihe as _reihe, spalte as _spalte

AUTOMATISCH = "Automatisch"


def _beschriftet(text: str, feld) -> QLabel:
    """Beschriftung mit Kürzel, die zum Feld springt."""
    t = QLabel(text)
    t.setBuddy(feld)
    return t


def _zahlfeld(wert: int, hoechstens: int) -> QSpinBox:
    """Ganzzahlfeld ab 1."""
    feld = QSpinBox()
    feld.setRange(1, hoechstens)
    feld.setValue(max(1, min(int(wert), hoechstens)))
    return feld


class ZeilennummernDialog(PanelFaehig, QDialog):
    """Dialog „Zeilennummer-Optionen“; ``ergebnis()`` liefert die Angaben für ``zeilennummern_einstellen`` des Editors."""
    def __init__(self, parent, jetzt: dict, *, arten, grenzen: dict):
        """``jetzt``: ``an``, ``neu``, ``start``, ``intervall``, ``abstand_mm`` des Abschnitts; ``arten``: (Schlüssel, Beschriftung) des Neubeginns in
        der Reihenfolge der Vorlage; ``grenzen``: Höchstwerte von ``start``, ``intervall`` und ``abstand_mm``."""
        super().__init__(parent)
        self.setWindowTitle("Zeilennummer-Optionen")
        self.setMinimumWidth(BREITE_ZEILENNUMMERN_DIALOG)
        v = _spalte("standard", self)

        self.an = haken("standard", "Z&eilennummern hinzufügen", an=bool(jetzt["an"]), aktion=lambda _an: self._auffrischen())
        v.addWidget(self.an)
        g = FormularGitter()
        self.start = _zahlfeld(jetzt["start"], int(grenzen["start"]))
        self.intervall = _zahlfeld(jetzt["intervall"], int(grenzen["intervall"]))
        self.abstand = spin(float(jetzt["abstand_mm"]), 0.0, float(grenzen["abstand_mm"]))
        self.abstand.setSpecialValueText(AUTOMATISCH)                    # 0 mm: die Nummern stehen im automatischen Abstand
        zaehlung = _reihe("standard")                                    # wie in der Vorlage: „Zählintervall“ rechts neben „Beginnen mit“
        zaehlung.addWidget(self.start, 1)
        zaehlung.addWidget(_beschriftet("&Zählintervall", self.intervall))
        zaehlung.addWidget(self.intervall, 1)
        g.zeile(_beschriftet("&Beginnen mit", self.start), zaehlung)
        g.zeile("&Abstand zum Text", self.abstand)
        liste = _spalte("eng")
        self._gruppe = QButtonGroup(self)
        self._arten = {}                                                   # Schlüssel des Neubeginns → Optionsfeld
        for schluessel, text in arten:
            self._arten[schluessel] = knopf = option("standard", text, an=schluessel == jetzt["neu"], gruppe=self._gruppe)
            liste.addWidget(knopf)
        if self._gruppe.checkedButton() is None:                         # unbekannter Neubeginn: wie „Fortlaufend“
            self._arten.get("", next(iter(self._arten.values()))).setChecked(True)
        g.zeile("Nummerierung", liste)
        v.addLayout(g)
        fussleiste(self, v, ok_text="Bestätigen")
        self._auffrischen()

    def kompakt_machen(self) -> None:
        """In der Seitenleiste (``ZusatzPanel``): ohne Mindestbreite, das Formular stellt die Beschriftungen bei Bedarf über die Felder."""
        self.setMinimumWidth(0)

    def _auffrischen(self) -> None:
        """Startwert, Zählintervall, Abstand und Nummerierung gelten nur mit eingeschalteten Zeilennummern."""
        an = self.an.isChecked()
        for feld in (self.start, self.intervall, self.abstand, *self._arten.values()):
            feld.setEnabled(an)

    def ergebnis(self) -> dict:
        """``an``, ``neu`` (Schlüssel des Neubeginns), ``start``, ``intervall`` und ``abstand_mm`` (0: automatisch)."""
        neu = next((k for k, knopf in self._arten.items() if knopf.isChecked()), "")
        return {"an": self.an.isChecked(), "neu": neu, "start": self.start.value(), "intervall": self.intervall.value(),
                "abstand_mm": float(self.abstand.value())}
