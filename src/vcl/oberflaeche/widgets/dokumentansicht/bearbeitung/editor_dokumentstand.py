"""Dokumentstand des Editors, wie Fenster und Statusleiste ihn abfragen: Änderungsstatus, Text, Längen, Grundschrift.

Der Änderungsstatus kommt aus dem Framework; ``geaendert_setzen(True)`` merkt zusätzlich Änderungen, die nicht am Text entstehen
(Kennwort, Seiteneinrichtung, Felder)."""
from __future__ import annotations

from writer.anbindung import standard_familie
from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_zeichenformat import STANDARD_PT


class DokumentstandTeil:
    """Änderungsstand und Zählungen des Dokuments."""
    _geaendert_erzwungen = False             # von ``geaendert_setzen(True)`` gesetzt
    _geaendert_gemeldet = False              # der zuletzt mit ``aenderungsstandGeaendert`` gemeldete Stand

    def ist_geaendert(self) -> bool:
        """Wahr bei ungespeicherten Änderungen."""
        return self._geaendert_erzwungen or _bearbeiten.dokument_geaendert(self.kennung)

    def geaendert_setzen(self, an: bool) -> None:
        """Änderungsmarke setzen oder zurücksetzen."""
        self._geaendert_erzwungen = bool(an)
        if not an:
            _bearbeiten.als_gespeichert_merken(self.kennung)
        self._aenderungsstand_melden()

    def _aenderungsstand_melden(self) -> None:
        """Meldet ``aenderungsstandGeaendert``, wenn sich der Änderungsstatus seit der letzten Meldung geändert hat."""
        jetzt = self.ist_geaendert()
        if jetzt != self._geaendert_gemeldet:
            self._geaendert_gemeldet = jetzt
            self.aenderungsstandGeaendert.emit(jetzt)

    def standardschrift(self) -> tuple[str, float]:
        """Familie und Größe (Punkt) der Grundschrift des Dokuments, so wie der Kern sie führt."""
        sf = _bearbeiten.dok_standardformat(self.kennung)
        return str(sf.get("schrift") or standard_familie()), float(sf.get("groesse_pt") or STANDARD_PT)

    def dokumenttext(self) -> str:
        """Der Text des Dokuments, Absätze durch Zeilenwechsel getrennt."""
        return _bearbeiten.dok_dokumenttext(self.kennung)

    def textlaenge(self) -> int:
        """Die Zahl der Zeichen des Dokumenttextes."""
        return len(self.dokumenttext())

    def wortzahl(self) -> int:
        """Anzahl der Wörter."""
        return len(self.dokumenttext().split())
