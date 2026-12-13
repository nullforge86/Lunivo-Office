"""Abschnitte am Editor: einfügen, anhängen, entfernen, zusammenführen, umbenennen, anspringen, Beginn und Seiteneinrichtung je Abschnitt,
leere Seite."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import Stelle


class AbschnitteTeil:
    """Abschnittsfunktionen des Editors."""
    def abschnitt_einfuegen(self, art: str = "naechste") -> int:
        """Abschnittsumbruch einfügen."""
        nr = [0]

        def f() -> bool:
            """Änderung ausführen und Nummer merken."""
            neu = _bearbeiten.aenderung_abschnitt_einfuegen(self.kennung, art)
            nr[0] = neu if neu is not None else 0
            return neu is not None
        self.ansicht._befehl(f)
        return nr[0]

    def abschnitt_entfernen(self) -> bool:
        """Aktuellen Abschnittsumbruch entfernen; im ersten Abschnitt den Wechsel zum zweiten (die Einrichtung des ersten bleibt)."""
        n = max(self.abschnitt_nr(), 1)
        if n >= self.abschnitte_anzahl():
            return False
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_abschnitt_entfernen(self.kennung, n, "vorher"))

    def abschnitt_anhaengen(self, nr: int) -> bool:
        """Hinter dem Abschnitt ``nr`` einen neuen, leeren beginnen; die Schreibmarke steht darin."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_abschnitt_anhaengen(self.kennung, nr) is not None)

    def abschnitte_zusammenfuehren(self, nr: int, ziel: int) -> bool:
        """Den Abschnitt ``nr`` mit dem Abschnitt ``ziel`` zusammenführen."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_abschnitte_zusammenfuehren(self.kennung, nr, ziel) is not None)

    def abschnitt_name(self, nr: int) -> str:
        """Vergebener Name des Abschnitts; leer: unbenannt."""
        return _bearbeiten.dok_abschnitt_name(self.kennung, nr)

    def abschnitt_umbenennen(self, nr: int, name: str) -> bool:
        """Dem Abschnitt einen Namen geben."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_abschnitt_umbenennen(self.kennung, nr, name))

    def abschnitt_gehe(self, n: int) -> None:
        """Zum Abschnitt springen."""
        erster = _bearbeiten.dok_abschnitt_erster_absatz(self.kennung, n)
        if erster is not None:
            _bearbeiten.auswahl_setzen(self.kennung, Stelle(erster, 0), Stelle(erster, 0))
            self.ansicht.nach_bewegung()

    # ---- Seiteneinrichtung je Abschnitt -----------------------------------------------------------------------------------------------
    def abschnitt_seite_setzen(self, nr: int, seite) -> None:
        """Seiteneinstellung des Abschnitts setzen."""
        self._seite_ersetzen(nr, seite)
        self.pageApplied.emit()

    def abschnitte_anzahl(self) -> int:
        """Anzahl der Abschnitte."""
        return _bearbeiten.dok_abschnitte_anzahl(self.kennung)

    def abschnitt_beginn(self, nr: int) -> str:
        """Beginnart des Abschnitts."""
        return _bearbeiten.dok_abschnitt_beginn(self.kennung, nr)

    def abschnitt_beginn_setzen(self, nr: int, art: str) -> None:
        """Beginnart setzen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_abschnitt_beginn_setzen(self.kennung, nr, art))

    # ---- Leere Seite --------------------------------------------------------------------------------------------------------------------
    def seite_letzter_block(self):
        """Der letzte Absatz des Haupttextes, der auf der Seite der Schreibmarke beginnt."""
        erg = self.ansicht.ergebnis()
        seite = erg.seite_von(_bearbeiten.auswahl(self.kennung).kopf.absatz_id)
        aus = None
        im_text = {aid for aid, _laenge in _bearbeiten.dok_absatzlaengen(self.kennung)}
        for aid in erg.reihenfolge:
            if erg.seite_von(aid) == seite and aid in im_text:
                aus = aid
        return _bearbeiten.dok_absatz(self.kennung, aus if aus is not None else _bearbeiten.auswahl(self.kennung).kopf.absatz_id)

    def leere_seite(self, quer: bool | None = None) -> None:
        """Ein neues, leeres Blatt hinter der Seite der Schreibmarke; der Text wird nicht geteilt. Hat das Blatt eine andere Ausrichtung als der
        Abschnitt, bekommt es einen eigenen Abschnitt (der Text danach geht in der alten Ausrichtung weiter)."""
        einrichtung = self.abschnitt_seite()
        eigene = quer is not None and bool(quer) != einrichtung.landscape

        letzter = self.seite_letzter_block().id
        blatt = None
        if eigene:
            blatt = einrichtung.copy()
            blatt.set_orientation(bool(quer))
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_leere_seite(self.kennung, letzter, None if blatt is None else blatt.als_felder(),
                                                                       einrichtung.als_felder()))
