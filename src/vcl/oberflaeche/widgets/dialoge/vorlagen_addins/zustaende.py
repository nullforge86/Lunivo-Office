"""Der Zustand des Fensters „Formatvorlagen und Add-Ins“: gewählte Vorlage, Schemaliste, Häkchen und Angaben."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.funktionen.xml_struktur import schemabibliothek


def vorlage_zeigen(d, pfad: str) -> None:
    """Gewählte Vorlage anzeigen."""
    eigen = d.daten["addins"]
    d.teile["vorlage"].setText(pfad.rsplit("/", 1)[-1] if pfad else _t(eigen["vorlage_normal"]))
    d.teile["voller_pfad"].setText(_t(eigen["voller_pfad"]).format(pfad))


def _alle(d) -> tuple:
    """Bibliothek samt angefügten Schemata."""
    return schemabibliothek.mit_angefuegten(d.bibliothek, tuple(sorted(d.angehakt)))


def angefuegte(d) -> tuple[str, ...]:
    """Adressen der angehakten Schemata."""
    return tuple(s.uri for s in _alle(d) if s.uri in d.angehakt)


def fuellen(d, uri: str = "") -> None:
    """Schemaliste füllen."""
    liste = d.teile["schemas"]
    liste.blockSignals(True)
    liste.clear()
    for schema in _alle(d):
        eintrag = QListWidgetItem(schema.anzeige)
        eintrag.setData(Qt.UserRole, schema)
        eintrag.setFlags(eintrag.flags() | Qt.ItemIsUserCheckable)
        eintrag.setCheckState(Qt.Checked if schema.uri in d.angehakt else Qt.Unchecked)
        liste.addItem(eintrag)
        if schema.uri == uri:
            liste.setCurrentItem(eintrag)
    liste.blockSignals(False)
    angaben_zeigen(d)


def haken(d, eintrag) -> None:
    """Häkchen eines Schemas übernehmen."""
    uri = eintrag.data(Qt.UserRole).uri
    if eintrag.checkState() == Qt.Checked:
        d.angehakt.add(uri)
    else:
        d.angehakt.discard(uri)


def angaben_zeigen(d) -> None:
    """Angaben zum gewählten Schema."""
    eintrag = d.teile["schemas"].currentItem()
    schema = None if eintrag is None else eintrag.data(Qt.UserRole)
    angaben = d.daten["angaben"]
    melden(d, "\n".join((_t(angaben["uri"]).format(schema.uri if schema else ""), _t(angaben["pfad"]).format(schema.pfad if schema else ""))))


def melden(d, text: str) -> None:
    """Meldung anzeigen."""
    d.teile["angaben"].setText(text)
