"""Der Zustand des Fensters „Inhaltsverzeichnis“: Felder aus dem Programmkern füllen, Teile freigeben, Einstellungen lesen und die Seitenansicht
mit den Zeilen des Kerns zeigen. Die Teile stehen in ``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.anbindung import fuellzeichen, inhaltsverzeichnis_ebenen, inhaltsverzeichnis_fuell, inhaltsverzeichnis_vorgabe


def fuellen(d, opt: dict) -> None:
    """Füllzeichen und Ebenenbereich aus dem Kern, dann die Einstellungen (sonst die Vorgabe); die Quellen („Optionen…“) merkt sich das Fenster."""
    t = d.teile
    o = {**inhaltsverzeichnis_vorgabe(), **opt}
    d.quellen = {s: o[s] for s in d.daten["quellen"]}
    for schl in inhaltsverzeichnis_fuell():
        t["fuell"].addItem(_t(d.daten["fuellzeichen"] + schl), schl)
    t["fuell"].setCurrentIndex(max(0, t["fuell"].findData(o["fuell"])))
    t["ebenen"].setRange(*inhaltsverzeichnis_ebenen())
    t["ebenen"].setValue(int(o["ebenen"]))
    for n in d.daten["haken"]:
        t[n].setChecked(bool(o[n]))


def ergebnis(d) -> dict:
    """Einstellungen des Verzeichnisses."""
    t = d.teile
    return {"fuell": t["fuell"].currentData() or "", "ebenen": int(t["ebenen"].value()), **{n: t[n].isChecked() for n in d.daten["haken"]},
            **d.quellen}


def beispiele(d) -> list[tuple[int, str, str]]:
    """Die Beispielzeilen der Seitenansicht (Ebene, Text, Seite) aus den Daten."""
    return [(b["ebene"], _t(d.daten["beispiel"]).format(b["ebene"]), str(b["seite"])) for b in d.daten["beispiele"]]


def auffrischen(d) -> None:
    """„Rechtsbündig“ nur mit Seitenzahlen, „Füllzeichen“ nur mit rechtsbündigen Seitenzahlen; Seitenansicht mit den Zeilen des Kerns."""
    t = d.teile
    t["rechts"].setEnabled(t["seitenzahlen"].isChecked())
    t["fuell"].setEnabled(t["seitenzahlen"].isChecked() and t["rechts"].isChecked())
    o = ergebnis(d)
    zeilen = ((z.ebene, z.text, z.seite) for z in d.vorschau_zeilen(beispiele(d), o))
    t["vorschau"].zeigen(zeilen, fuellzeichen=fuellzeichen().get(o["fuell"], ("", "", ""))[1])
