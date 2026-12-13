"""Der Zustand des Fensters „Querverweis“: Verweistypen aus dem Programmkern, Möglichkeiten „Verweisen auf“ und Ziele je Typ, Freigaben, Ergebnis.
Die Teile stehen in ``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.anbindung import verweisen_auf, verweistypen


def fuellen(d) -> None:
    """Verweistypen aus dem Kern; „Als Hyperlink einfügen“ nach den Daten."""
    d.teile["art"].addItems(list(verweistypen()))
    d.teile["link"].setChecked(d.daten["link_an"])


def art_gewaehlt(d) -> None:
    """Möglichkeiten „Verweisen auf“, Überschrift der Liste und die Ziele des gewählten Verweistyps."""
    t, art = d.teile, d.teile["art"].currentText()
    t["auf"].clear()
    for k, text in verweisen_auf(art):
        t["auf"].addItem(text, k)
    fuer = d.daten["fuer"]
    t["liste_titel"].setText(_t(fuer[art]) if art in fuer else _t(d.daten["fuer_sonst"]).format(art))
    t["liste"].clear()
    for z in d.ziele:
        if z.art == art:
            it = QListWidgetItem(z.text[:d.daten["zeichen_ziel"]]); it.setData(Qt.UserRole, z); t["liste"].addItem(it)
    auffrischen(d)


def auffrischen(d) -> None:
    """„Oben/unten“ nur bei Seiten- und Nummernverweisen, „Einfügen“ nur mit gewähltem Ziel."""
    t = d.teile
    t["oben_unten"].setEnabled(t["auf"].currentData() in d.daten["oben_unten_bei"])
    d.zeile.ok.setEnabled(t["liste"].currentItem() is not None)


def ergebnis(d):
    """Ziel und Art des Verweises."""
    it = d.teile["liste"].currentItem()
    return (it.data(Qt.UserRole) if it else None), d.teile["auf"].currentData()
