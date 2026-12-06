"""Die Aktionen der Schemabibliothek, unter den Namen, die die Knöpfe in den Daten nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtWidgets import QInputDialog

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen
from writer.funktionen.xml_struktur import schemabibliothek

from .zustaende import fuellen, gewaehlt, melden


def aktionen(d) -> dict[str, Callable]:
    return {"hinzufuegen": partial(_hinzufuegen, d), "umbenennen": partial(_umbenennen, d), "loeschen": partial(_loeschen, d),
            "neu_lesen": partial(_neu_lesen, d)}


def _lesen(d, pfad: str) -> bool:
    d.bibliothek, uri, grund = schemabibliothek.hinzufuegen(d.bibliothek, pfad)
    if grund:
        melden(d, grund)
        return False
    fuellen(d, uri)
    return True


def _hinzufuegen(d) -> None:
    datei = d.daten["schema_datei"]
    for pfad in datei_waehlen(d, _t(datei["titel"]), "", _t(datei["filter"]))[:1]:
        _lesen(d, pfad)


def _neu_lesen(d) -> None:
    schema = gewaehlt(d)
    if schema is not None and _lesen(d, schema.pfad):
        melden(d, _t(d.daten["bibliothek"]["aktualisiert"]))


def _umbenennen(d) -> None:
    schema = gewaehlt(d)
    if schema is None:
        return
    eigen = d.daten["bibliothek"]
    alias, ok = QInputDialog.getText(d, _t(eigen["titel"]), _t(eigen["alias_frage"]), text=schema.anzeige)
    if ok:
        d.bibliothek = schemabibliothek.umbenennen(d.bibliothek, schema.uri, alias)
        fuellen(d, schema.uri)


def _loeschen(d) -> None:
    schema = gewaehlt(d)
    if schema is not None:
        d.bibliothek = schemabibliothek.entfernen(d.bibliothek, schema.uri)
        fuellen(d)
