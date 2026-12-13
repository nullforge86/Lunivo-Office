"""Die Aktionen des Fensters „Quellen verwalten“, unter den Namen, die die Knöpfe in ``quellen.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.dialoge.verweise.quelle_dialog import QuelleDialog
from vcl.oberflaeche.widgets.dialoge.verweise.quellen_zustaende import aktuelle, fuellen


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"neu": partial(_neu, d), "bearbeiten": partial(_bearbeiten, d), "loeschen": partial(_loeschen, d), "zitat": partial(_zitat, d)}


def _neu(d) -> None:
    """Quelle anlegen."""
    q = QuelleDialog(d)
    if q.exec():
        d.verweise.quelle_neu(**q.ergebnis()); fuellen(d)


def _bearbeiten(d) -> None:
    """Gewählte Quelle bearbeiten."""
    q = aktuelle(d)
    if q:
        f = QuelleDialog(d, q)
        if f.exec():
            d.verweise.quelle_aendern(q.tag, **f.ergebnis()); fuellen(d)


def _loeschen(d) -> None:
    """Gewählte Quelle entfernen."""
    q = aktuelle(d)
    if q:
        d.verweise.quelle_entfernen(q.tag); fuellen(d)


def _zitat(d) -> None:
    """Zitat der gewählten Quelle einfügen und schließen."""
    q = aktuelle(d)
    if q:
        d.verweise.zitat_einfuegen(q.tag); d.accept()
