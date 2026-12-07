"""Teile einer Seite oder eines Fensters aus Daten: Hinweise, Listen, Zeilenfelder und Knöpfe, wie ``ressourcen/daten/*.json`` sie nennt.
Wie die Teile stehen, sagt der ``aufbau`` derselben Daten (``bausteine.zustaende.anordnen``)."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QListWidget, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_KURZ, HOEHE_LISTE_REITER
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

_HOEHEN = {"kurz": HOEHE_LISTE_KURZ, "reiter": HOEHE_LISTE_REITER}


def teile_aus_daten(daten: dict, aktionen: Mapping) -> dict[str, QWidget]:
    """Widgets aus der Datenbeschreibung erzeugen."""
    teile: dict[str, QWidget] = {name: hinweis_label(_t(stichwort) if stichwort else "") for name, stichwort in daten.get("hinweise", {}).items()}
    teile.update({name: _liste(d) for name, d in daten.get("listen", {}).items()})
    teile.update({name: _zeile(d) for name, d in daten.get("zeilenfelder", {}).items()})
    teile.update({name: knopf_aus_daten(d, aktionen[d["aktion"]]) for name, d in daten.get("knoepfe", {}).items()})
    return teile


def _liste(daten: dict) -> QListWidget:
    """Liste aus den Daten."""
    liste = QListWidget()
    liste.setMinimumHeight(_HOEHEN[daten["hoehe"]])
    liste.setAccessibleName(_t(daten["name"]))
    return liste


def _zeile(daten: dict) -> QWidget:
    """Eingabezeile aus den Daten."""
    feld = zeilenfeld("frei", name=_t(daten["name"]))
    feld.setReadOnly(daten.get("nur_lesen", False))
    return feld
