"""Speichern-Fenster, Seitenleiste: Titel, „Lokal“ und die Orte (Startseite, Desktop, Dokumente, Laufwerke, Andere Orte)."""
from __future__ import annotations

import os

from PySide6.QtCore import QDir, QSize, QStandardPaths, QStorageInfo, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QLabel, QListWidget, QListWidgetItem, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, HOEHE_KNOPF_GROSS, ICON_SPEICHERN_ORT
from vcl.oberflaeche.widgets.bausteine.farben import rolle as rolle_
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_leiste import symbol


def ordner_von(art) -> str:
    """Standardordner der Art, falls vorhanden."""
    p = QStandardPaths.writableLocation(art)
    return p if p and os.path.isdir(p) else ""


def orte_liste() -> list[tuple[str, str, QIcon]]:
    """Die Orte, die das Fenster anbietet: Startseite, Desktop, Dokumente, eingehängte Laufwerke, Andere Orte — (Text, Pfad, Symbol)."""
    orte = []
    for text, pfad, ic in ((_t("speichern.persoenlicher_ordner"), QDir.homePath(), symbol("house")),
                           (_t("speichern.schreibtisch"), ordner_von(QStandardPaths.DesktopLocation), symbol("monitor")),
                           (_t("speichern.dokumente"), ordner_von(QStandardPaths.DocumentsLocation), symbol("files"))):
        if pfad:
            orte.append((text, pfad, ic))
    for vol in QStorageInfo.mountedVolumes():                   # eingehängte Laufwerke (USB-Stick, zweite Platte)
        wurzel = vol.rootPath()
        if vol.isValid() and vol.isReady() and wurzel.startswith(("/media/", "/run/media/")):
            orte.append((os.path.basename(wurzel) or vol.displayName(), wurzel, symbol("hard-drive")))
    orte.append((_t("speichern.andere_orte"), "/", symbol("ellipsis")))
    return orte


class Seitenleiste:
    """``widget`` ist die farbig abgesetzte Spalte; ``orte`` die Liste darin."""

    def __init__(self, titel: str, gehe_zu, eintraege: list[tuple[str, object, QIcon]] | None = None):
        """``eintraege``: eigene Zeilen (Text, Kennung, Symbol) statt der Orte; ``gehe_zu`` bekommt dann die Kennung."""
        self.widget = QWidget(); self.widget.setObjectName("sfLinks")
        lv = spalte("panel", self.widget)
        t = QLabel(titel); t.setObjectName("sfTitel"); t.setWordWrap(True)
        lv.addWidget(t)
        if eintraege is None:
            gruppe = QLabel(_t("speichern.lokal")); rolle_(gruppe, "hinweis")
            lv.addWidget(gruppe)
        self.orte = QListWidget(); self.orte.setObjectName("sfOrte")
        self.orte.setIconSize(QSize(ICON_SPEICHERN_ORT, ICON_SPEICHERN_ORT))
        self.orte.setSpacing(ABSTAND_ENG)
        self.orte.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff); self.orte.setTextElideMode(Qt.ElideMiddle)
        if eintraege is not None:
            for text, kennung, ic in eintraege:
                self._ort(text, kennung, ic)
        else:
            for text, pfad, ic in orte_liste():
                self._ort(text, pfad, ic)
        self.orte.itemClicked.connect(lambda it: gehe_zu(it.data(Qt.UserRole)))
        lv.addWidget(self.orte, 1)

    def _ort(self, text: str, pfad, ic: QIcon) -> None:
        """Ort in die Seitenleiste eintragen."""
        it = QListWidgetItem(ic, "  " + text)
        it.setSizeHint(QSize(0, HOEHE_KNOPF_GROSS))                           # feste Zeilenhöhe: nichts überlappt, egal welches Thema
        it.setData(Qt.UserRole, pfad)
        if isinstance(pfad, str):
            it.setToolTip(pfad)
        self.orte.addItem(it)

    def markieren(self, pfad) -> None:
        """Ort des Pfads markieren."""
        for i in range(self.orte.count()):
            it = self.orte.item(i)
            it.setSelected(it.data(Qt.UserRole) == pfad)
