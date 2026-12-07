"""Speichern-Fenster, Fußbereich: Dateiname, Dateityp und die Knöpfe Abbrechen / Speichern."""
from __future__ import annotations

from PySide6.QtWidgets import QComboBox, QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_GROSS, BREITE_SPEICHERN_KNOPF, HOEHE_KNOPF_GROSS
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf_baustein
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, reihe
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


def knopfzeile(ok_text: str):
    """Zeile rechts unten: Abbrechen, dann die Hauptaktion — (Layout, Hauptknopf, Abbrechen-Knopf)."""
    ok = knopf_baustein("standard", ok_text, objektname="sfSpeichern", standard=True)
    abbrechen = knopf_baustein("standard", _t("speichern.abbrechen"))
    zeile = reihe("inhalt")                                      # eigene Zeile rechts: Abbrechen, dann die Hauptaktion
    zeile.addStretch(1)
    for k in (abbrechen, ok):
        k.setMinimumHeight(HOEHE_KNOPF_GROSS); k.setFixedWidth(BREITE_SPEICHERN_KNOPF)
        zeile.addWidget(k)
    return zeile, ok, abbrechen


class Fussbereich:
    """``formular`` (Name, Typ) und ``knoepfe`` sind Layouts für die rechte Seite."""

    def __init__(self, name: str, vorwahl: str, typen: list[tuple], oeffnen: bool):
        """Baut Fussbereich auf."""
        self.formular = FormularGitter(); self.formular.einspaltig = True; self.formular.beschriftung_voll = True
        self.formular.beschriftungsabstand = ABSTAND_GROSS; self.formular.zeilenabstand = ABSTAND_GROSS
        self.name = Auswahlfeld(); self.name.setEditable(True); self.name.setInsertPolicy(QComboBox.NoInsert)
        self.name.setEditText(name)
        self.typ = Auswahlfeld()
        for endung, filtertext in typen:
            self.typ.addItem(filtertext, None if oeffnen else endung)
        self.typ.setCurrentIndex(max(0, next((i for i, (e, _f) in enumerate(typen) if e == vorwahl), 0)))
        self.knoepfe, self.k_speichern, self.k_abbrechen = knopfzeile(_t("speichern.speichern"))
        for feld in (self.name, self.typ):
            feld.setMinimumHeight(HOEHE_KNOPF_GROSS)
        self.beschriftung_name = QLabel(_t("speichern.datei_name")); self.beschriftung_name.setBuddy(self.name)
        self.beschriftung_typ = QLabel(_t("speichern.datei_typ")); self.beschriftung_typ.setBuddy(self.typ)
        self.formular.zeile(self.beschriftung_name, self.name)
        self.formular.zeile(self.beschriftung_typ, self.typ)

    def modus(self, oeffnen: bool, nur_ordner: bool) -> None:
        """Beschriftung für Öffnen, Speichern oder Ordnerwahl."""
        if oeffnen:
            self.k_speichern.setText(_t("speichern.oe_ffnen"))
        if nur_ordner:                                               # Ordner wählen: kein Dateityp, der Ordner steht im Namensfeld
            self.beschriftung_name.setText(_t("speichern.ordner_feld"))
            self.beschriftung_typ.hide(); self.typ.hide()
            self.k_speichern.setText(_t("speichern.auswaehlen"))
