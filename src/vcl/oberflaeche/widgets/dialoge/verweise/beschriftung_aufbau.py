"""Teile und Raster der Verweise-Fenster („Beschriftung“, „Indexeintrag festlegen“, „Indizes“, „Inhaltsverzeichnis“, „Querverweis“, „Quellen“, „Textmarke“ …):
Welche Teile es gibt und wie sie im ``FormularGitter`` stehen, sagt ``ressourcen/daten/<fenster>.json``; gebaut wird aus den Bausteinen.

Teile: ``zeilenfelder`` (``form``, ``platzhalter``, ``schmal``: ohne Mindestbreite), ``auswahlfelder``, ``zahlfelder`` (Baustein ``spin``), ``schalter``,
``haken``, ``listen`` und ``rasterlisten`` (Liste aus Rasterzeilen im Rahmen; ``hoehe`` benennt die Mindesthöhe), ``beschriftungen``,
``optionen`` (Optionsfelder; ``gruppe`` nennt die Gruppe, die unter ihrem Namen bei den Teilen steht, ``nummer`` ihre Stelle darin), ``knoepfe``,
``hinweise``. Teile, die das Fenster selbst baut (eine Vorschau), gibt es vorher in die Teile.

Aufbau-Blöcke: ``{"zeile": Teil, "titel": Stichwort}`` (Beschriftung links, Feld rechts), ``{"ueber": Teil, "titel": Stichwort}`` (Beschriftung
darüber), ``{"breit": Teil}``, ``{"nebeneinander": [Teile]}`` (gleich breit in einer Rasterzeile, mit ``"titel"`` hinter der Beschriftung),
``{"fluss": [Teile]}`` (links hintereinander), ``{"reihe": [{"teil": Teil, "titel": Stichwort}, …]}`` (Felder nebeneinander, Beschriftung darüber),
``{"paar": [Teil, Teil]}`` (ein Teil als Beschriftung des anderen), ``{"abschnitt": Stichwort}`` (Abschnittstitel).
Die Beschriftung eines Teils steht danach unter ``<Teil>_titel`` in den Teilen."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QButtonGroup, QDoubleSpinBox, QLabel, QListWidget, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, DROPDOWN_MIN_ZEICHEN, DROPDOWN_ZEICHEN_KURZ, HOEHE_LISTE_MITTEL, HOEHE_LISTE_ZIEL
from vcl.oberflaeche.widgets.bausteine.felder import spin
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen
from vcl.oberflaeche.widgets.bausteine.zustaende import (FlussLayout, FormularGitter, UmbruchSchalter, abschnittstitel, rollflaeche, spalte,
    tabellen_gitter)
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.dialoge.verweise.dialog_hilfen import titel as _titel

_ZEICHEN = {"min": DROPDOWN_MIN_ZEICHEN, "kurz": DROPDOWN_ZEICHEN_KURZ}
_HOEHEN = {"mittel": HOEHE_LISTE_MITTEL, "ziel": HOEHE_LISTE_ZIEL}


def name(stichwort: str) -> str:
    """Text eines Stichworts ohne Kürzelzeichen (Name eines Feldes)."""
    return _t(stichwort).replace("&", "")


def teile(daten: dict, aktionen: Mapping) -> dict[str, QWidget]:
    """Bedienteile aus der Datenbeschreibung."""
    gebaut: dict[str, QWidget] = {n: _zeilenfeld(d) for n, d in daten.get("zeilenfelder", {}).items()}
    gebaut.update({n: _auswahlfeld(d) for n, d in daten.get("auswahlfelder", {}).items()})
    gebaut.update({n: _zahlfeld(d) for n, d in daten.get("zahlfelder", {}).items()})
    gebaut.update({n: UmbruchSchalter(_t(s)) for n, s in daten.get("schalter", {}).items()})
    gebaut.update({n: haken("standard", _t(s)) for n, s in daten.get("haken", {}).items()})
    for n, d in daten.get("optionen", {}).items():
        gruppe = gebaut.setdefault(d["gruppe"], QButtonGroup())
        gebaut[n] = option("standard", _t(d["text"]), an=d.get("an", False), gruppe=gruppe, nummer=d["nummer"])
    gebaut.update({n: knopf_aus_daten(d, aktionen[d["aktion"]] if "aktion" in d else None) for n, d in daten.get("knoepfe", {}).items()})
    gebaut.update({n: text_label("", umbruch=False) for n in daten.get("hinweise", ())})
    gebaut.update({n: QLabel(_t(s)) for n, s in daten.get("beschriftungen", {}).items()})      # Kürzel wirken, sobald der Zustand ein Feld zuordnet
    gebaut.update({n: _liste(d) for n, d in daten.get("listen", {}).items()})
    gebaut.update({n: _rasterliste(d) for n, d in daten.get("rasterlisten", {}).items()})
    return gebaut


def _zeilenfeld(daten: dict):
    """Eingabezeile mit Namen, wahlweise mit Platzhaltertext und ohne Mindestbreite (schmale Seitenleiste)."""
    feld = zeilenfeld(daten.get("form", "standard"), name=name(daten["name"]))
    if "platzhalter" in daten:
        feld.setPlaceholderText(_t(daten["platzhalter"]))
    if daten.get("schmal"):
        feld.setMinimumWidth(0)
    return feld


def _zahlfeld(daten: dict) -> QDoubleSpinBox:
    """Ganzzahliges Zahlfeld aus dem Baustein ``spin``, mit Namen; den Bereich setzt der Zustand der Funktion."""
    feld = spin(0, suffix="", decimals=0)
    feld.setAccessibleName(name(daten["name"]))
    return feld


def _liste(daten: dict) -> QListWidget:
    """Liste mit Namen und der benannten Mindesthöhe."""
    liste = QListWidget()
    liste.setAccessibleName(name(daten["name"]))
    liste.setMinimumHeight(_HOEHEN[daten["hoehe"]])
    return liste


def _rasterliste(daten: dict) -> QWidget:
    """Rollende Liste aus Rasterzeilen im Rahmen; die Zeilen legt der Zustand der Funktion in ``gitter``."""
    halter = rahmen("panel")
    innen = QWidget()
    halter.gitter = tabellen_gitter(innen, oben_links=True)
    rolle = rollflaeche(innen)
    rolle.setMinimumHeight(_HOEHEN[daten["hoehe"]])
    spalte("panel", halter).addWidget(rolle)
    return halter


def _auswahlfeld(daten: dict) -> Auswahlfeld:
    """Auswahlfeld mit Namen und den festen Einträgen der Daten."""
    feld = Auswahlfeld()
    feld.setAccessibleName(name(daten["name"]))
    feld.addItems([_t(s) for s in daten.get("eintraege", ())])
    if "zeichen" in daten:
        feld.zeichen(_ZEICHEN[daten["zeichen"]])
    return feld


def formular(aufbau: list, teile_: dict[str, QWidget]) -> FormularGitter:
    """Die Teile nach dem Aufbau ins Raster legen; Beschriftungen kommen als ``<Teil>_titel`` zu den Teilen."""
    g = FormularGitter()
    for block in aufbau:
        if "zeile" in block or "ueber" in block:
            teil = block.get("zeile") or block["ueber"]
            feld = teile_[teil]
            titel = teile_[f"{teil}_titel"] = _titel(_t(block["titel"]), feld)
            if "zeile" in block:
                g.zeile(titel, feld)
            else:
                g.breit(titel); g.breit(feld)
        elif "nebeneinander" in block:
            felder = [teile_[t] for t in block["nebeneinander"]]
            titel = _titel(_t(block["titel"]), felder[0]) if "titel" in block else None
            g.nebeneinander(*felder, beschriftung=titel)
        elif "fluss" in block:
            fluss = FlussLayout(ABSTAND_KLEIN, links=True)
            for t in block["fluss"]:
                fluss.addWidget(teile_[t])
            g.breit(fluss)
        elif "reihe" in block:
            paare = []
            for b in block["reihe"]:
                feld = teile_[b["teil"]]
                teile_[f"{b['teil']}_titel"] = _titel(_t(b["titel"]), feld)
                paare.append((teile_[f"{b['teil']}_titel"], feld))
            g.reihe(*paare)
        elif "paar" in block:
            g.zeile(teile_[block["paar"][0]], teile_[block["paar"][1]])
        elif "abschnitt" in block:
            g.breit(abschnittstitel(_t(block["abschnitt"])))
        else:
            g.breit(teile_[block["breit"]])
    return g
