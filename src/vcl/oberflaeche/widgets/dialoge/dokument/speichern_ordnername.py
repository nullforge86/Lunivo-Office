"""Speichern-Fenster: das kleine Fenster „Neuer Ordner“."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_GROSS, BREITE_ORDNERNAME_DIALOG, GROESSE_ORDNERNAME_KNOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf_baustein, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe, spalte


def ordner_name_fragen(parent) -> str:
    """Fragt den Namen eines neuen Ordners; leer bei Abbruch."""
    d = QDialog(parent)
    d.setWindowTitle(_t("speichern.neuer_ordner"))
    d.setMinimumWidth(BREITE_ORDNERNAME_DIALOG)
    v = spalte("fenster", d)
    feld = zeilenfeld("gross", _t("speichern.neuer_ordner")); feld.selectAll()
    beschriftung = QLabel(_t("speichern.name_des_ordners")); beschriftung.setBuddy(feld)
    v.addWidget(beschriftung); v.addWidget(feld); v.addSpacing(ABSTAND_GROSS)
    knoepfe = reihe("standard"); knoepfe.addStretch(1)
    ok = knopf_baustein("standard", _t("speichern.anlegen"), objektname="sfSpeichern", standard=True)
    ab = knopf_baustein("standard", _t("speichern.abbrechen"), rolle="aktion")
    for k in (ok, ab):
        k.setMinimumSize(*GROESSE_ORDNERNAME_KNOPF); knoepfe.addWidget(k)
    v.addLayout(knoepfe)
    ok.clicked.connect(d.accept); ab.clicked.connect(d.reject)
    feld.textChanged.connect(lambda t: ok.setEnabled(bool(t.strip())))
    return feld.text().strip() if d.exec() == QDialog.Accepted else ""
