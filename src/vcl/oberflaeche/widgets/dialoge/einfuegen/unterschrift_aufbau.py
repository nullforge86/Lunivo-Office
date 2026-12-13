"""Teile und Reiter des Fensters „Unterschrift“. Welche Teile es gibt und wie sie in den Reitern stehen, sagt ``ressourcen/daten/unterschrift.json``; gebaut wird
aus den Bausteinen mit dem Datenaufbau der Fenster (``teile_aus_fensterdaten``, ``formular_aus_daten``). Selbst gebaut werden hier nur die Teile, die
die Daten nicht beschreiben: Zeichenfläche, Farbfelder, Schriftwahl und Vorschauen (``farbfelder``, ``vorschauen``)."""
from __future__ import annotations

from collections.abc import Callable, Mapping

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_VORSCHAU_KLEIN
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter, Zeichenfeld
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, spalte
from vcl.oberflaeche.widgets.dialoge.verweise import formular_aus_daten, teile_aus_fensterdaten
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.menues.dropdown import Schriftauswahl


def teile(daten: dict, aktionen: Mapping[str, Callable], zeichner: Mapping[str, Callable]) -> dict[str, QWidget]:
    """Alle Teile des Fensters; ``zeichner`` malt je Vorschau ihr Bild."""
    gebaut = teile_aus_fensterdaten(daten, aktionen)
    gebaut["flaeche"] = Zeichenfeld(_t(daten["flaeche"]))
    titel = _t(daten["farbtitel"]).replace("&", "")
    gebaut.update({n: FarbFeld(daten["farbe"], titel) for n in daten["farbfelder"]})
    gebaut["schrift"] = Schriftauswahl()
    gebaut.update({n: VorschauFlaeche(zeichner[n], HOEHE_VORSCHAU_KLEIN) for n in daten["vorschauen"]})
    return gebaut


def reiter(daten: dict, teile_: dict[str, QWidget]) -> AngepassteReiter:
    """Die Reiter in der Reihenfolge der Daten, jeder mit seinem Aufbau."""
    r = AngepassteReiter()
    for seite in daten["reiter"]:
        w = QWidget()
        v = spalte("standard", w)
        v.addLayout(formular_aus_daten(seite["aufbau"], teile_))
        v.addStretch(1)
        r.addTab(w, _t(seite["text"]))
    return r


def unten(daten: dict, teile_: dict[str, QWidget]) -> FormularGitter:
    """Was unter den Reitern steht (Speichern)."""
    return formular_aus_daten(daten["unten"], teile_)
