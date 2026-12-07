"""Der Zustand der Schemabibliothek: Liste, Wahl, Angaben und welche Knöpfe gehen."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


def gewaehlt(d):
    """Gewähltes Schema."""
    eintrag = d.teile["schemas"].currentItem()
    return None if eintrag is None else next((s for s in d.bibliothek if s.uri == eintrag.data(Qt.UserRole)), None)


def fuellen(d, uri: str = "") -> None:
    """Schemaliste füllen."""
    liste = d.teile["schemas"]
    liste.clear()
    for schema in d.bibliothek:
        eintrag = QListWidgetItem(schema.anzeige)
        eintrag.setData(Qt.UserRole, schema.uri)
        liste.addItem(eintrag)
        if schema.uri == uri:
            liste.setCurrentItem(eintrag)
    nachziehen(d)


def nachziehen(d) -> None:
    """Knöpfe und Angaben nachführen."""
    schema = gewaehlt(d)
    for name in ("einstellungen", "loeschen"):
        d.teile[name].setEnabled(schema is not None)
    d.teile["aktualisieren"].setEnabled(schema is not None and bool(schema.pfad))
    angaben = d.daten["angaben"]
    melden(d, "\n".join((_t(angaben["uri"]).format(schema.uri if schema else ""), _t(angaben["pfad"]).format(schema.pfad if schema else ""))))


def melden(d, text: str) -> None:
    """Meldung anzeigen."""
    d.teile["angaben"].setText(text)
