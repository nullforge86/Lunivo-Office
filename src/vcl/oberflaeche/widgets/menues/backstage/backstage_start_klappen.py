"""Startseite — Klappen: Menü eines Dokuments, Dokumenttyp und Sortierung, gebaut aus ``daten/dashboard.json`` mit dem Menü-Baustein.

Die Menüs entstehen ohne Eltern-Widget wie die Menüs des Writer-Bands, sonst griffen die Regeln der Seite nur auf einzelne Zeilen.
Als Menüs einer Dashboard-Seite tragen sie deren Grundschrift (``grundschrift``), damit sie neben der Seite nicht kleiner wirken."""
from __future__ import annotations

from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget

from dashboard.kontextmenues import dokumentmenue_zeilen
from dashboard.werkzeugleisten import filterzeilen, sortierzeilen
from dashboard.werte import Dokumenteintrag
from vcl.oberflaeche.widgets.bausteine.farben import grundschrift
from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, menue_aus_daten


def _zeigen(zeilen: list[dict], anschluss: MenueAnschluss, ort: QPoint) -> None:
    """Menü aus ``zeilen`` an ``ort`` zeigen."""
    menue = MenueListe()
    grundschrift(menue)
    menue_aus_daten(menue, zeilen, anschluss)
    menue.exec(ort)


def dokumentmenue(seite, e: Dokumenteintrag, ort: QPoint) -> None:
    """Menü eines Dokuments (⋮ und rechte Maustaste); „Favorit“ trägt einen Haken und schaltet um."""
    _zeigen(dokumentmenue_zeilen(), MenueAnschluss(
        aktionen={"oeffnen": lambda: seite._dokument_oeffnen(e.pfad), "ordner": lambda: seite._ordner_zeigen(e.pfad),
                  "favorit": lambda _wert: seite._favorit_umschalten(e.pfad, not e.favorit), "entfernen": lambda: seite._dokument_entfernen(e.pfad)},
        zustaende={"vorhanden": lambda: e.vorhanden, "favorit": lambda: e.favorit}), ort)


def _unter(anker: QWidget) -> QPoint:
    """Ort unter dem Knopf."""
    return anker.mapToGlobal(anker.rect().bottomLeft())


def sortiermenue(seite, anker: QWidget) -> None:
    """Auswahl der Sortierung."""
    _zeigen(sortierzeilen(), MenueAnschluss(aktionen={"sortieren": seite._sortierung_waehlen}, zustaende={"sortierung": seite._sortierung}),
            _unter(anker))


def filtermenue(seite, anker: QWidget) -> None:
    """Auswahl des Dokumenttyps."""
    _zeigen(filterzeilen(), MenueAnschluss(aktionen={"filtern": seite._art_waehlen}, zustaende={"dokumenttyp": lambda: seite.start_art}),
            _unter(anker))
