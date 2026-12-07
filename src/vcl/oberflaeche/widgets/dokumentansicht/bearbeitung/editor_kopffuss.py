"""Kopf- und Fußzeilen im Editor: der Bearbeiter direkt auf der Seite, Zeilen setzen, Seitenzahl einfügen, Felder neu rechnen.

``KopfFussTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss import KopfFussBearbeiter


class KopfFussTeil:
    """Kopf- und Fußzeile im Editor."""
    def _kf(self):
        """Der Kopf-/Fußzeilen-Bearbeiter, solange die Schreibmarke dort steht (dann wirken die Start-Werkzeuge auf die Zeile), sonst ``None``."""
        kf = self._kopffuss
        return kf if kf is not None and kf.aktiv and kf.im_feld else None

    def kopffuss(self) -> KopfFussBearbeiter:
        """Der Bearbeiter für Kopf- und Fußzeile direkt auf der Seite (wird beim ersten Aufruf angelegt)."""
        if self._kopffuss is None:
            self._kopffuss = KopfFussBearbeiter(self)
        return self._kopffuss

    def kopffuss_zeile_setzen(self, zeile: str, text: str, ausrichtung: str) -> None:
        """Kopf- oder Fußzeile (``header``, ``footer``, ``first_header``, ``first_footer``) des Abschnitts an der Schreibmarke durch Text ersetzen."""
        index = self.abschnitt_nr()
        self.ansicht._befehl(lambda: _bearbeiten.kopffuss_zeile_setzen(self.kennung, index, zeile, text, ausrichtung))
        self.pageApplied.emit()

    def seitenzahl_einfuegen(self) -> None:
        """Die Seitenzahl in die Fußzeile des Abschnitts an der Schreibmarke setzen."""
        index = self.abschnitt_nr()
        self.ansicht._befehl(lambda: _bearbeiten.seitenzahl_einfuegen(self.kennung, index))
        self.pageApplied.emit()

    def felder_aktualisieren(self) -> None:
        """Rechnet die Felder neu, deren Ergebnis das Dokument selbst bestimmt (Nummern der Beschriftungen)."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_beschriftungen_nummerieren(self.kennung))

    # ---- Seitenzahlen --------------------------------------------------------------------------------------------------------------------
    def seitenzahl_anwenden(self, w: dict) -> None:
        """Seitenzahl nach den Werten des Fensters: für das ganze Dokument, ab der aktuellen Seite (neuer Abschnitt) oder den aktuellen Abschnitt."""
        erster, abschnitt = None, 0
        if w["bereich"] == "seite":
            erg = self.ansicht.ergebnis()
            seite = max(0, self.aktuelle_seite() - 1)
            erster = next((p.block_id for p in erg.seiten[seite].plaetze if p.art == "zeile"), None)
        elif w["bereich"] != "dokument":
            abschnitt = self.abschnitt_nr()
        self.ansicht._befehl(lambda: _bearbeiten.seitenzahl_setzen(self.kennung, w["bereich"], erster, abschnitt, w["ort"], w["ausrichtung"], w["muster"], w["format"],
                                                                 w["start"], w["kapitel"], True))
        self.pageApplied.emit()

    def seitenzahl_zone(self, bereich: str, zone: str, ausr: str, muster: str, zahl: str) -> None:
        """Seitenzahl in Kopf- oder Fußzeile (``zone``) für das Dokument, ab der aktuellen Seite (neuer Abschnitt) oder den aktuellen Abschnitt."""
        erster, abschnitt = None, 0
        if bereich == "seite":
            erg = self.ansicht.ergebnis()
            erster = next((p.block_id for p in erg.seiten[max(0, self.aktuelle_seite() - 1)].plaetze if p.art == "zeile"), None)
        elif bereich != "dokument":
            abschnitt = self.abschnitt_nr()
        self.ansicht._befehl(lambda: _bearbeiten.seitenzahl_setzen(self.kennung, bereich, erster, abschnitt, zone, ausr, muster, zahl))
        self.pageApplied.emit()
