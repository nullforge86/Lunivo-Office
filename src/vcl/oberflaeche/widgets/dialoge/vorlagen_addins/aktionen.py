"""Die Aktionen des Fensters „Formatvorlagen und Add-Ins“, unter den Namen, die die Knöpfe in den Daten nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen
from vcl.oberflaeche.widgets.dialoge.schemabibliothek import SchemabibliothekDialog
from writer.funktionen.xml_struktur import schemabibliothek

from .zustaende import fuellen, melden, vorlage_zeigen


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"vorlage_waehlen": partial(_vorlage_waehlen, d), "hinzufuegen": partial(_schema_hinzufuegen, d), "bibliothek": partial(_bibliothek, d)}


def _waehlen(d, datei: dict) -> list:
    """Eine Datei auswählen."""
    return datei_waehlen(d, _t(datei["titel"]), "", _t(datei["filter"]))[:1]


def _vorlage_waehlen(d) -> None:
    """Dokumentvorlage wählen."""
    for pfad in _waehlen(d, d.daten["addins"]["vorlage_datei"]):
        d.vorlage_neu = pfad
        vorlage_zeigen(d, pfad)


def _schema_hinzufuegen(d) -> None:
    """XML-Schema hinzufügen."""
    for pfad in _waehlen(d, d.daten["schema_datei"]):
        d.bibliothek, uri, grund = schemabibliothek.hinzufuegen(d.bibliothek, pfad)
        if grund:
            melden(d, grund)
            return
        d.angehakt.add(uri)                # wer es hier hinzufügt, will es am Dokument
        fuellen(d, uri)


def _bibliothek(d) -> None:
    """Schemabibliothek öffnen."""
    fenster = SchemabibliothekDialog(d, d.bibliothek)
    if fenster.exec() == QDialog.Accepted:
        weg = {s.uri for s in d.bibliothek} - {s.uri for s in fenster.bibliothek}
        d.bibliothek = fenster.bibliothek
        d.angehakt -= weg
        fuellen(d)
