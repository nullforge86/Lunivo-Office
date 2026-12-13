"""Die Aktionen des Fensters „Beschriftung“, unter den Namen, die die Knöpfe in ``beschriftung.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_zustaende import vorspann
from vcl.oberflaeche.widgets.dialoge.verweise.etikett_dialog import EtikettDialog
from vcl.oberflaeche.widgets.dialoge.verweise.nummerierung_dialog import NummerierungDialog


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"neu": partial(_neu, d), "loeschen": partial(_loeschen, d), "nummerierung": partial(_nummerierung, d)}


def _neu(d) -> None:
    """Neue Bezeichnung anlegen („Beschriftung hinzufügen“)."""
    e = EtikettDialog(d)
    t = e.bezeichnung() if e.exec() else ""
    if t:
        label = d.teile["label"]
        if label.findText(t) < 0:
            label.addItem(t); d.eigene.append(t)
        label.setCurrentText(t)


def _loeschen(d) -> None:
    """Eigene Bezeichnung löschen."""
    label = d.teile["label"]
    t = label.currentText()
    if t in d.eigene:
        d.eigene.remove(t)
        label.removeItem(label.currentIndex())


def _nummerierung(d) -> None:
    """„Nummerierung der Beschriftung“ öffnen und die Wahl übernehmen."""
    n = NummerierungDialog(d, d.zahl, d.kapitel)
    if n.exec():
        d.zahl, d.kapitel = n.zahl(), n.kapitel()
        vorspann(d)
