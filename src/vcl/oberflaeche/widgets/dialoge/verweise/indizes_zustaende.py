"""Der Zustand des Fensters „Indizes“: Felder aus dem Programmkern füllen, Teile nach dem Typ freigeben, Einstellungen und Beispiele der
Seitenansicht lesen. Die Teile stehen in ``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.anbindung import (fuellzeichen, inhaltsverzeichnis_fuell, stichwortverzeichnis_spalten, stichwortverzeichnis_sprachen, stichwortverzeichnis_typen,
    stichwortverzeichnis_vorgabe)


def fuellen(d, optionen: dict) -> None:
    """Sprachen, Füllzeichen und Spaltenbereich aus dem Kern, dann die Einstellungen des vorhandenen Stichwortverzeichnisses (sonst die Vorgabe)."""
    t = d.teile
    for code in stichwortverzeichnis_sprachen():
        t["sprache"].addItem(_t(d.daten["sprachen"] + code), code)
    for schl in inhaltsverzeichnis_fuell():
        t["fuell"].addItem(_t(d.daten["fuellzeichen"] + schl), schl)
    t["spalten"].setRange(*stichwortverzeichnis_spalten())
    o = {**stichwortverzeichnis_vorgabe(), **optionen}
    typen = stichwortverzeichnis_typen()
    t["typ"].button(typen.index(o["typ"]) if o["typ"] in typen else 0).setChecked(True)
    t["spalten"].setValue(int(o["spalten"]))
    t["sprache"].setCurrentIndex(max(0, t["sprache"].findData(o["sprache"])))
    t["rechts"].setChecked(bool(o["rechts"]))
    t["fuell"].setCurrentIndex(max(0, t["fuell"].findData(o["fuell"])))


def _eingezogen(d) -> bool:
    """Ist der Typ „Einzug“ gewählt (nur dann stehen Seitenzahlen rechtsbündig)?"""
    return einstellungen(d)["typ"] == stichwortverzeichnis_typen()[0]


def auffrischen(d) -> None:
    """„Seitenzahlen rechtsbündig“ nur bei „Einzug“, „Füllzeichen“ nur mit rechtsbündigen Seitenzahlen; Seitenansicht erneuern."""
    t = d.teile
    eingezogen = _eingezogen(d)
    t["rechts"].setEnabled(eingezogen)
    for n in d.daten["rechts_teile"]:
        t[n].setEnabled(eingezogen and t["rechts"].isChecked())
    o = einstellungen(d)
    zeilen = ((z.ebene, z.text, z.seite) for z in d.vorschau_zeilen(beispiele(d), o))
    t["vorschau"].zeigen(zeilen, o["spalten"], fuellzeichen().get(o["fuell"], ("", "", ""))[1])


def einstellungen(d) -> dict:
    """Einstellungen des Stichwortverzeichnisses: Typ, Spalten, Sprache, rechtsbündig, Füllzeichen."""
    t = d.teile
    return {"typ": stichwortverzeichnis_typen()[max(0, t["typ"].checkedId())], "spalten": int(t["spalten"].value()),
            "sprache": t["sprache"].currentData() or "", "rechts": t["rechts"].isChecked(), "fuell": t["fuell"].currentData() or ""}


def beispiele(d) -> list[tuple[str, str, int, str]]:
    """Die Beispieleinträge der Seitenansicht (Haupteintrag, Untereintrag, Seite, Querverweis) aus den Daten."""
    return [(_t(b["haupt"]), _t(b["unter"]) if "unter" in b else "", int(b.get("seite", 0)), _t(b["siehe"]) if "siehe" in b else "")
            for b in d.daten["beispiele"]]
