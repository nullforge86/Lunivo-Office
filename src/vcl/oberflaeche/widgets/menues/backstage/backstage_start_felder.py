"""Startseite — Felder: Suche, Dokumenttyp, Sortierung und Wechsel Liste/Kacheln."""
from __future__ import annotations

from PySide6.QtWidgets import QLineEdit

from dashboard.anbindung import reiterplan
from dashboard.werkzeugleisten import ansichten, sortierzeilen
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

from .backstage_start_klappen import filtermenue, sortiermenue


def suchfeld(seite) -> QLineEdit:
    """„Dokumente suchen …“."""
    return zeilenfeld("standard", platzhalter=_t("dashboard.suche"), name=_t("dashboard.suche"), bei_aenderung=lambda _text: seite._liste_fuellen())


def _klappknopf(stichwort: str, gewaehlt: str, oeffnen) -> object:
    """„Bezeichnung: Wahl ▾“; ``oeffnen(knopf)`` zeigt das Menü darunter."""
    k = knopf("klein", _t(stichwort).format(gewaehlt), rolle="filter", hand=True)
    k.clicked.connect(lambda: oeffnen(k))
    return k


def werkzeuge_fuellen(seite, zeile) -> None:
    """Die Knöpfe unter der Suche in ``zeile`` legen: Dokumenttyp, Sortierung und Ansicht kompakt nebeneinander."""
    art = next(_t(r.text) for r in reiterplan() if r.art == seite.start_art)
    zeile.addWidget(_klappknopf("dashboard.filter.knopf", art, lambda k: filtermenue(seite, k)))
    sortierung = next(_t(z["text"]) for z in sortierzeilen() if z["wert"] == seite._sortierung())
    zeile.addWidget(_klappknopf("dashboard.sortierung.knopf", sortierung, lambda k: sortiermenue(seite, k)))
    for a in ansichten():
        zeile.addWidget(werkzeugknopf("symbol", symbol=a["symbol"], hand=True, tooltip=_t(a["text"]), umschaltbar=True,
                                      an=a["schluessel"] == seite._ansicht(), aktion=lambda wert=a["schluessel"]: seite._ansicht_waehlen(wert)))
    zeile.addStretch(1)
