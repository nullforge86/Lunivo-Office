"""Anzeige zur Überprüfung: mit oder ohne Markup, oder das Original ohne die verfolgten Änderungen (schreibgeschützt)."""
from __future__ import annotations

from core.aenderungsverfolgung import vergleich as fassungen
from framework.befehle.ausfuehrung import lesen
from framework.schnittstellen.anzeigeports import VorschauPort
from framework.sitzungen import sitzung as _steuerung

ANZEIGEN = ("Endgültige Version enthält Markups", "Endgültige Version", "Original enthält Markups", "Original")
ORIGINAL = 3


class AnzeigeBefehle:
    """Befehle für die Anzeige von Änderungen und Kommentaren in der Vorschau."""
    def __init__(self, kennung: int | None, vorschau: VorschauPort):
        """Befehle für das Dokument und die Vorschau anlegen."""
        self._kennung = kennung
        self._vorschau = vorschau

    def index(self) -> int:
        """Welche Anzeige gerade gilt (Index in ``ANZEIGEN``)."""
        if self._vorschau.aktiv("original"):
            return ORIGINAL
        return 0 if (self._kennung is None or _steuerung.markup_an(self._kennung)) else 1

    def setzen(self, index: int) -> None:
        """Was das Dokumentfenster zeigt: mit oder ohne Markup, oder das Original ohne die verfolgten Änderungen."""
        if self._kennung is None:
            return
        if index == ORIGINAL:
            original = lesen(self._kennung, lambda s: fassungen.original(s.dokument))
            if original is not None:
                self._vorschau.zeigen(_steuerung._neben(original), "original")
            return
        if self._vorschau.aktiv("original"):
            self._vorschau.beenden()
        _steuerung.markup_setzen(self._kennung, index != 1)
