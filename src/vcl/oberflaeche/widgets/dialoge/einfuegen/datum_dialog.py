"""„Datum und Uhrzeit“ als kurze Klappe unter der Schreibmarke: oben der Kalender, darunter „Format ▸“, „Sprache ▸“ und
„Automatisch aktualisieren“. Ein Klick auf einen Tag fügt ihn im gewählten Format ein.

Die Zeilen stehen in ``ressourcen/daten/datum.json`` (Abschnitt ``einfuegen``); Monatsblatt und heutiger Tag kommen aus der Steuerschicht
(``writer.funktionen.objekte``), Formate und Sprachen aus ``rendering.formen.bedienung``. Die Klappe fügt nichts selbst ein: der Tag ruft
``einfuegen(tag, format, sprache, automatisch)`` des Aufrufers."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QPoint, QTimer

from vcl.oberflaeche.rendering.formen.bedienung import DATUM_SPRACHEN
from vcl.oberflaeche.rendering.textfelder import datum_text
from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, menue_aus_daten
from writer.funktionen.objekte import kalender_blatt, kalender_monat


class DatumKlappe(MenueListe):
    """Die Klappe; die Wahl unter „Format ▸“ oder „Sprache ▸“ wird gemerkt und öffnet sie an derselben Stelle wieder."""

    def __init__(self, sprache: str, fmt: str, einfuegen: Callable[[tuple[int, int, int], str, str, bool], None], merken: Callable[[str, str], None]):
        """``sprache``/``fmt``: zuletzt gewählte Sprache und Format; ``einfuegen(tag, format, sprache, automatisch)`` fügt ein, ``merken(name, wert)``
        speichert eine neue Wahl („sprache“ oder „format“)."""
        super().__init__()
        self._sprache = sprache if sprache in DATUM_SPRACHEN else next(iter(DATUM_SPRACHEN))
        self._format = fmt if fmt in self._formate() else self._formate()[0]
        self._einfuegen, self._merken = einfuegen, merken
        self._auto = False
        self._ort = QPoint()
        self._anschluss = MenueAnschluss(
            aktionen={"tag": self._tag_waehlen, "format": self._format_waehlen, "sprache": self._sprache_waehlen, "automatisch": self._auto_setzen},
            zustaende={"monat": lambda: (*kalender_monat(), self._sprache), "blatt": kalender_blatt, "format": lambda: (self._format,),
                       "sprache": lambda: (self._sprache,), "automatisch": lambda: self._auto},
            listen={"formate": lambda: [(datum_text(fmt, self._sprache), fmt) for fmt in self._formate()],
                    "sprachen": lambda: [(name, k) for k, (name, _formate) in DATUM_SPRACHEN.items()]})
        self._aufbauen()

    def zeigen(self, ort: QPoint) -> None:
        """Die Klappe an ``ort`` (global) öffnen."""
        self._ort = ort
        self.popup(ort)

    def _formate(self) -> list[str]:
        """Die Formate der gewählten Sprache."""
        return list(DATUM_SPRACHEN[self._sprache][1])

    def _aufbauen(self) -> None:
        """Zeilen aus den Daten (neu) aufbauen."""
        self.clear()
        menue_aus_daten(self, lade("datum")["einfuegen"], self._anschluss)
        self.adjustSize()

    def _wieder_oeffnen(self) -> None:
        """Nach einer Wahl im Untermenü (sie hat die Klappe geschlossen) an derselben Stelle neu öffnen."""
        QTimer.singleShot(0, lambda: (self._aufbauen(), self.zeigen(self._ort)))

    def _tag_waehlen(self, jahr: int, monat: int, tag: int) -> None:
        """Tag im Kalender: im gewählten Format einfügen."""
        self._einfuegen((jahr, monat, tag), self._format, self._sprache, self._auto)

    def _format_waehlen(self, fmt: str) -> None:
        """Format gewählt: merken."""
        self._format = fmt
        self._merken("format", fmt)
        self._wieder_oeffnen()

    def _sprache_waehlen(self, sprache: str) -> None:
        """Sprache gewählt: merken; gibt es das Format dort nicht, gilt ihr erstes."""
        self._sprache = sprache
        self._merken("sprache", sprache)
        if self._format not in self._formate():
            self._format = self._formate()[0]
            self._merken("format", self._format)
        self._wieder_oeffnen()

    def _auto_setzen(self, an: bool) -> None:
        """„Automatisch aktualisieren“ umgeschaltet."""
        self._auto = an
