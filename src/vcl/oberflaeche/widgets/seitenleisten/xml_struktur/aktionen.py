"""Die Aktion der Seite „XML-Struktur“: das Fenster öffnen und sein Ergebnis in Einstellungen und Dokument übernehmen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtWidgets import QDialog, QMessageBox

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.vorlagen_addins import VorlagenAddinsDialog
from writer.funktionen.xml_struktur import schemadokument

from .anschluss import bibliothek, bibliothek_merken, schemas_anfuegen, vorlage_anfuegen


def aktionen(seite) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"oeffnen": partial(_oeffnen, seite)}


def _oeffnen(seite) -> None:
    """Vorlagen und Schemata öffnen und nachführen."""
    _vorlagen_und_schemas(seite)
    seite.aktualisieren()


def _vorlagen_und_schemas(seite) -> None:
    """Dialog „Vorlagen und Add-Ins“."""
    fenster, ed = seite.fenster, seite.fenster.current_editor()
    if ed is None:
        return
    d = VorlagenAddinsDialog(fenster, schemadokument.dokumentvorlage(ed.kennung), bibliothek(fenster), schemadokument.dokument_schemas(ed.kennung))
    if d.exec() != QDialog.Accepted:
        return
    bibliothek_merken(fenster, d.bibliothek)
    schemas_anfuegen(ed, d.angefuegt())
    grund = vorlage_anfuegen(ed, d.vorlage_neu) if d.vorlage_neu else ""
    if grund:
        QMessageBox.information(fenster, _t(seite.daten["addins"]["titel"]), grund)
