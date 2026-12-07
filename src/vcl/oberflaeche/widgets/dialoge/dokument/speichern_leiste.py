"""Speichern-Fenster, Werkzeugzeile: Zurück, Vor, Hoch, Pfadleiste, Neuer Ordner, Liste/Kacheln – und der Werkzeugknopf dafür."""
from __future__ import annotations

import os

from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QToolButton

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    ABSTAND_MITTEL, GROESSE_SPEICHERN_WERKZEUGKNOPF, HOEHE_KNOPF_GROSS, ICON_PFADTRENNER, ICON_SPEICHERN_WERKZEUG,
)
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen_baustein
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import raender, reihe


def symbol(name: str, px: int = 20) -> QIcon:
    """Symbol nach Namen."""
    return symbole.symbolbild(name, px)


def werkzeug_knopf(ic: QIcon, tipp: str, aktion, pruefbar: bool = False) -> QToolButton:
    """Werkzeugknopf mit Symbol und Aktion."""
    k = werkzeugknopf("standard"); k.setIcon(ic); k.setToolTip(tipp)
    k.setIconSize(QSize(ICON_SPEICHERN_WERKZEUG, ICON_SPEICHERN_WERKZEUG))
    k.setFixedSize(*GROESSE_SPEICHERN_WERKZEUGKNOPF); k.setCheckable(pruefbar)
    if ic.isNull():
        k.setText(tipp[:1])
    k.clicked.connect(lambda _=False: aktion())
    return k


class Werkzeugzeile:
    """Die Knöpfe und die Pfadleiste; ``zeile`` ist das Layout für die rechte Seite."""

    def __init__(self, zurueck, vor, hoch, neuer_ordner, liste, kacheln):
        """Baut Werkzeugzeile auf."""
        self.zeile = reihe("eng")
        self.k_zurueck = werkzeug_knopf(symbol("arrow-left"), _t("speichern.zurueck"), zurueck)
        self.k_vor = werkzeug_knopf(symbol("arrow-right"), _t("speichern.vor"), vor)
        self.k_hoch = werkzeug_knopf(symbol("arrow-up"), _t("speichern.uebergeordneter_ordner"), hoch)
        for k in (self.k_zurueck, self.k_vor, self.k_hoch):
            self.zeile.addWidget(k)
        self.pfad_leiste = rahmen_baustein("flach", name="sfPfad")
        self.pfad_leiste.setMinimumHeight(HOEHE_KNOPF_GROSS)
        self.pfad_layout = reihe("pfadleiste", self.pfad_leiste)
        self.zeile.addWidget(self.pfad_leiste, 1)
        self.zeile.addSpacing(ABSTAND_MITTEL)
        self.zeile.addWidget(werkzeug_knopf(symbol("folder-plus"), _t("speichern.neuer_ordner"), neuer_ordner))
        self.k_liste = werkzeug_knopf(symbol("list"), _t("speichern.liste"), liste, pruefbar=True)
        self.k_kacheln = werkzeug_knopf(symbol("layout-grid"), _t("speichern.kacheln"), kacheln, pruefbar=True)
        self.zeile.addWidget(self.k_liste); self.zeile.addWidget(self.k_kacheln)

    def pfad_zeigen(self, ordner: str, gehe_zu) -> None:
        """Pfadknöpfe zum Ordner aufbauen."""
        while self.pfad_layout.count():
            w = self.pfad_layout.takeAt(0).widget()
            if w is not None:
                w.deleteLater()
        teile = [p for p in ordner.split(os.sep) if p]
        stufen = [(os.sep, os.sep)]
        for i, t in enumerate(teile):
            stufen.append((t, os.sep + os.sep.join(teile[: i + 1])))
        for i, (text, ziel) in enumerate(stufen):
            k = werkzeugknopf("standard", text, tooltip=ziel)
            k.clicked.connect(lambda _=False, z=ziel: gehe_zu(z))
            self.pfad_layout.addWidget(k)
            if 0 < i < len(stufen) - 1 or (i == 0 and len(stufen) > 1):
                pfeil = QLabel()
                pfeil.setPixmap(symbole.symbolbild("chevron-right", ICON_PFADTRENNER).pixmap(ICON_PFADTRENNER, ICON_PFADTRENNER))
                raender(pfeil, "pfadtrenner")
                self.pfad_layout.addWidget(pfeil)
        self.pfad_layout.addStretch(1)

    def zustand(self, zurueck: bool, vor: bool, hoch: bool) -> None:
        """Navigationsknöpfe freigeben."""
        self.k_zurueck.setEnabled(zurueck); self.k_vor.setEnabled(vor); self.k_hoch.setEnabled(hoch)

    def ansicht(self, nr: int) -> None:
        """Gewählte Ansicht markieren."""
        self.k_liste.setChecked(nr == 0)
        self.k_kacheln.setChecked(nr == 1)
