"""Befehlsseite — eine Seite aus Titel, Gruppen und Befehlsknöpfen, vollständig aus einer Beschreibung gebaut.

Texte stehen in der Beschreibung nur als Stichwörter (``texte.json``). Die Beschreibung (aus ``baukasten.basis.daten``) lautet: ``{"titel", "gruppen": [{"name", "hinweis", "knoepfe": [...]}]}``; ein Knopf hat
``text``, ``symbol`` und genau eines von ``befehl`` / ``seite`` / ``aktion`` (sowie auf Wunsch ``datei`` für ein Dateiformatsymbol). Was ein
Knopf tut, entscheidet der Aufrufer über ``ausloeser(knopf)``; ob er bedienbar ist, über ``aktiv(knopf)``. Maße kommen aus ``mass``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf_baustein

from vcl.oberflaeche.widgets.bausteine.abstaende import RasterSpalte
from vcl.oberflaeche.widgets.bausteine.zustaende.rollen import reihe as _reihe, spalte as _spalte

from typing import Callable

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QScrollArea, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL, ABSTAND_SPALTE, ICON_GROSS, ICON_KNOPF_GROSS, RAND_BACKSTAGE_SEITE
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.symbole import datei_symbol
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


def zurueck_knopf(titel: str, zurueck: Callable[[], None]) -> QPushButton:
    """Der Rückweg einer Unterseite oder Ansicht: Pfeil nach links mit dem Namen der Seite — EIN Knopf für Optionen, Handbuch und jede Unterseite."""
    return knopf_baustein("standard", titel, symbol="arrow-left", objektname="optZurueck", ohne_rand=True, hand=True,
                          tooltip=_t("datei.inhaltsseite.zurueck.tipp"), name=titel, aktion=zurueck)


def seitentitel(v: RasterSpalte, titel: str, zurueck: Callable[[], None] | None = None) -> None:
    """Die Titelzeile einer Seite. Mit ``zurueck`` ist sie der Rückweg-Knopf (Unterseite), sonst die schlichte Überschrift (Seite aus dem Menü)."""
    if zurueck is None:
        t = QLabel(titel); t.setObjectName("bsTitel"); v.addWidget(t)
    else:
        zeile = _reihe("standard"); zeile.addWidget(zurueck_knopf(titel, zurueck)); zeile.addStretch(1)
        v.addLayout(zeile)


def seitenrahmen(titel: str = "", zurueck: Callable[[], None] | None = None) -> tuple[QScrollArea, RasterSpalte]:
    """Leere, scrollbare Seite mit Titelzeile — der Boden für jede Seite der Datei-Ansicht. ``zurueck``: siehe ``seitentitel``."""
    sa = QScrollArea(); sa.setObjectName("bsSeite"); sa.setWidgetResizable(True); sa.setFrameShape(QFrame.NoFrame)
    inh = QWidget(); v = _spalte("seite", inh)
    if titel:
        seitentitel(v, titel, zurueck); v.addSpacing(ABSTAND_SPALTE)
    sa.setWidget(inh)
    return sa, v


def gruppenkopf(v: RasterSpalte, name: str, hinweis: str = "") -> None:
    """Überschrift einer Befehlsgruppe."""
    v.addSpacing(ABSTAND_MITTEL)
    if name:
        g = QLabel(name); g.setObjectName("bsGruppe"); v.addWidget(g)
    if hinweis:
        h = QLabel(hinweis); h.setObjectName("bsHinweis"); h.setWordWrap(True); v.addWidget(h)


def befehlsknopf(v: RasterSpalte, spec: dict, ausloeser: Callable[[dict], None], aktiv: Callable[[dict], bool] = lambda _k: True) -> QPushButton:
    """Knopf eines Befehls."""
    k = knopf_baustein("standard", _t(spec["text"]), objektname="bsKnopf", hand=True)
    sym = datei_symbol(spec["datei"]) if spec.get("datei") else None
    if sym is not None and not sym.isNull():                       # eigenes, vollständiges Dateiformatblatt
        k.setIcon(sym); k.setIconSize(QSize(ICON_KNOPF_GROSS, ICON_KNOPF_GROSS))
    elif spec.get("symbol") and symbole.hat(spec["symbol"]):
        symbole.setze(k, spec["symbol"], ICON_GROSS)
    k.setEnabled(aktiv(spec))
    k.clicked.connect(lambda _=False, s=spec: ausloeser(s))
    v.addWidget(k)
    return k


def befehlsseite_bauen(beschreibung: dict, ausloeser: Callable[[dict], None], aktiv: Callable[[dict], bool] = lambda _k: True,
                 zurueck: Callable[[], None] | None = None) -> QScrollArea:
    """Seite mit Befehlsknöpfen aus der Beschreibung bauen."""
    sa, v = seitenrahmen(_t(beschreibung["titel"]) if beschreibung.get("titel") else "", zurueck)
    for gruppe in beschreibung.get("gruppen", []):
        if gruppe.get("name") or gruppe.get("hinweis"):
            gruppenkopf(v, _t(gruppe["name"]) if gruppe.get("name") else "", _t(gruppe["hinweis"]) if gruppe.get("hinweis") else "")
        for k in gruppe.get("knoepfe", []):
            befehlsknopf(v, k, ausloeser, aktiv)
    v.addStretch(1)
    return sa


def inhaltsseite(titel: str, inhalt: QWidget, scrollen: bool = True, zurueck: Callable[[], None] | None = None) -> QWidget:
    """Seite mit Titel, deren Inhalt ein fertiges Widget aus einem Fachmodul ist (z. B. die Tastenkürzel). ``scrollen=False``: der Inhalt scrollt selbst.
    ``zurueck``: siehe ``seitentitel``."""
    if scrollen:
        sa, v = seitenrahmen(titel, zurueck)
        v.addWidget(inhalt, 1)
        return sa
    w = QWidget(); w.setObjectName("bsInhalt")
    v = _spalte("seite", w)
    seitentitel(v, titel, zurueck); v.addWidget(inhalt, 1)
    return w
