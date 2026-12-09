"""Startseite — linke Leiste: Neu erstellen, Bereiche, Anwendungen, Einstellungen. Breite und Fläche bestimmt die ``Arbeitsflaeche``."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QLabel, QWidget

from dashboard.hauptfenster import navigation, neuknoepfe
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK, ICON_LISTE
from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.symbole import blatt_symbol
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte


def _eintrag(text: str, aktion, **mehr):
    """Ein Eintrag der Leiste."""
    return knopf("standard", text, rolle="navigation", hand=True, aktion=aktion, **mehr)


def start_leiste(seite) -> tuple[QWidget, dict]:
    """→ (Leiste, Knöpfe der Bereiche nach Schlüssel); ``seite`` stellt die Aktionen."""
    leiste = QWidget()
    v = _spalte("panel", leiste)
    v.addWidget(knopf("gross", _t("dashboard.neu_erstellen"), rolle="hauptaktion", hand=True, aktion=seite._neues_dokument))
    v.addSpacing(ABSTAND_BLOCK)
    bereiche = {}
    for e in navigation():
        k = _eintrag(_t(e.text), lambda s=e.schluessel: seite._bereich_waehlen(s), umschaltbar=e.bereich, an=e.schluessel == seite.start_bereich)
        v.addWidget(k)
        if e.bereich:
            bereiche[e.schluessel] = k
    v.addSpacing(ABSTAND_BLOCK)
    abschnitt = QLabel(_t("dashboard.anwendungen"))
    rolle(abschnitt, "abschnitt")
    v.addWidget(abschnitt)
    for n in neuknoepfe():
        k = _eintrag(_t("dashboard.reiter." + n.art), seite._zum_editor if n.bereit else None, aktiv=n.bereit,
                     tooltip="" if n.bereit else _t("dashboard.neu.spaeter"))
        k.setIcon(blatt_symbol(n.art))
        k.setIconSize(QSize(ICON_LISTE, ICON_LISTE))
        v.addWidget(k)
    v.addStretch(1)
    v.addWidget(_eintrag(_t("dashboard.einstellungen"), seite._einstellungen, symbol="settings"))
    return leiste, bereiche
