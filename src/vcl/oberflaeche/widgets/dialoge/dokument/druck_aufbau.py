"""Raster der Druckeinstellungen: Reiter „Standard“ des Druckfensters wie die Vorlage und die Fenster, die das Druckmenü öffnet („Seite einrichten“).
Welche Teile es gibt und wie sie im ``FormularGitter`` stehen, sagen ``ressourcen/daten/drucken.json`` und ``seite_einrichten.json``; gebaut wird
aus den Bausteinen. Felder mit eigenem Zustand (Drucker, Kopien, Papier, Seitenbereich, Blattseiten) baut das Druckfenster und gibt sie vorher in
die Teile.

Teile: ``auswahl`` (``[Textstichwort, Wert]``), ``beschriftungen``, ``zahlfelder`` (Baustein ``spin``, in Millimetern; ``ganz``: ganze Zahl),
``haken``, ``knoepfe`` und ``pro_blatt`` (Kacheln „Seiten pro Blatt“).

Aufbau-Blöcke: ``{"titel": Stichwort, "feld": [Blöcke]}`` (Beschriftung links, die Teile der Zeile rechts daneben, Blöcke wie bei
``anordnen``), ``{"feld": …}`` (über die ganze Breite),
``{"linie": true}`` (Trennlinie zwischen den Gruppen)."""
from __future__ import annotations

from collections.abc import Callable, Mapping

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.felder import spin
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.schrift import text_label, trennlinie
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, anordnen, reihe
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld, MenueListe


def auswahl(eintraege: list) -> Auswahlfeld:
    """Auswahlfeld mit den Einträgen der Daten: ``[Textstichwort, Wert]``."""
    feld = Auswahlfeld()
    for stichwort, wert in eintraege:
        feld.addItem(_t(stichwort), wert)
    return feld


def zahlfeld(daten: dict):
    """Zahlfeld aus dem Baustein ``spin``: in Millimetern oder, mit ``ganz``, als ganze Zahl; den Wert setzt der Zustand."""
    if daten.get("ganz"):
        feld = spin(daten["von"], daten["von"], daten["bis"], suffix="", decimals=0)
    else:
        feld = spin(daten["von"], daten["von"], daten["bis"])
    feld.setAccessibleName(_t(daten["name"]).replace("&", ""))
    return feld


def teile(daten: dict, aktionen: Mapping[str, Callable]) -> dict[str, QWidget]:
    """Die Teile, die die Daten nennen; ``aktionen`` nennt, was die Knöpfe tun."""
    gebaut: dict[str, QWidget] = {n: auswahl(e) for n, e in daten.get("auswahl", {}).items()}
    gebaut.update({n: text_label(_t(s)) for n, s in daten.get("beschriftungen", {}).items()})   # bricht in der schmalen Seitenleiste um
    gebaut.update({n: zahlfeld(d) for n, d in daten.get("zahlfelder", {}).items()})
    gebaut.update({n: haken("standard", _t(d["text"])) for n, d in daten.get("haken", {}).items()})
    gebaut.update({n: knopf_aus_daten(d, aktionen[d["aktion"]] if "aktion" in d else None) for n, d in daten.get("knoepfe", {}).items()})
    pro_blatt = daten.get("pro_blatt")
    if pro_blatt is None:
        return gebaut
    for k in pro_blatt["kacheln"]:
        gebaut[f"blatt_{k['wert']}"] = werkzeugknopf(pro_blatt["form"], _t(k["text"]), symbol=k["symbol"], symbolgroesse="gross", umschaltbar=True,
                                                     aktion=lambda w=k["wert"]: aktionen["pro_blatt"](w))
    mehr = pro_blatt["mehr"]
    gebaut["blatt_mehr"] = werkzeugknopf(pro_blatt["form"], _t(mehr["text"]), symbol=mehr["symbol"], symbolgroesse="gross", umschaltbar=True,
                                         aktion=aktionen["mehr"])
    return gebaut


def kachelwerte(daten: dict) -> list[int]:
    """Die Seitenzahlen pro Blatt, die eine eigene Kachel haben."""
    return [k["wert"] for k in daten["pro_blatt"]["kacheln"]]


def mehr_klappe(daten: dict, anker: QWidget, aktuell: int, waehlen: Callable[[int], None]) -> None:
    """Klappe „Mehr“ unter ihrer Kachel: die übrigen Seitenzahlen pro Blatt, die gewählte mit Haken."""
    mehr = daten["pro_blatt"]["mehr"]
    klappe = MenueListe()
    for n in mehr["werte"]:
        klappe.eintrag(_t(mehr["eintrag"]).format(n), lambda n=n: waehlen(n), haken=n == aktuell)
    klappe.popup_anker(anker)
    anker.klappe = klappe                                         # offen halten, solange die Kachel lebt
    klappe.popup(anker.mapToGlobal(anker.rect().bottomLeft()))


def formular(aufbau: list, teile_: Mapping[str, QWidget]) -> FormularGitter:
    """Die Teile nach dem Aufbau ins Raster: eine Zeile je Block, Beschriftungen in einer Spalte, Trennlinien zwischen den Gruppen."""
    g = FormularGitter()
    g.einspaltig = True
    for block in aufbau:
        if block.get("linie"):
            g.breit(trennlinie())
            continue
        feld = reihe("standard")
        anordnen(feld, block["feld"], teile_)
        if "titel" in block:
            g.zeile(_t(block["titel"]), feld)
        else:
            g.breit(feld)
    return g
