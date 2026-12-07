"""Auswahl und Schreibmarke des Editors: Stellen im Rohtext (Absätze durch ein Zeichen getrennt) lesen, Text an der Auswahl einfügen
und löschen. Gelesen und geändert wird über die Befehle des Frameworks (``writer.funktionen.bearbeiten``) anhand der Kennung."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten


class AuswahlTeil:
    # ---- Stellen ---------------------------------------------------------------------------------------------------------------------
    """Auswahlfunktionen des Editors."""
    def schreibmarke(self) -> int:
        """Die Stelle der Schreibmarke im Rohtext (bei einer Auswahl ihr bewegliches Ende)."""
        return self.position_im_text(_bearbeiten.auswahl(self.kennung).kopf)

    def auswahl_anker(self) -> int:
        """Das feste Ende der Auswahl im Rohtext; ohne Auswahl die Schreibmarke."""
        return self.position_im_text(_bearbeiten.auswahl(self.kennung).anker)

    def auswahl_grenzen(self) -> tuple[int, int]:
        """(Anfang, Ende) der Auswahl im Rohtext; ohne Auswahl zweimal die Schreibmarke."""
        a = _bearbeiten.auswahl(self.kennung)
        anker, kopf = self.position_im_text(a.anker), self.position_im_text(a.kopf)
        return min(anker, kopf), max(anker, kopf)

    def hat_auswahl(self) -> bool:
        """Wahr, wenn Text ausgewählt ist."""
        von, bis = self.auswahl_grenzen()
        return von != bis

    def auswahl_text(self) -> str:
        """Der ausgewählte Text, Absätze durch U+2029 getrennt (wie ``rohtext``); ohne Auswahl leer."""
        von, bis = self.auswahl_grenzen()
        return self.rohtext()[von:bis]

    def wort_an_marke(self) -> tuple[int, int]:
        """(Anfang, Ende) des Wortes an der Schreibmarke im Rohtext; steht sie in keinem Wort, zweimal die Schreibmarke."""
        t = self.rohtext()
        von = bis = self.schreibmarke()
        while von > 0 and t[von - 1].isalnum():
            von -= 1
        while bis < len(t) and t[bis].isalnum():
            bis += 1
        return von, bis

    def absatz_bei_marke(self) -> tuple[int, int, int]:
        """(Nummer, Anfang, Ende) des Absatzes an der Schreibmarke: die Nummer zählt ab 0, Anfang und Ende sind Stellen im Rohtext."""
        pos = self.schreibmarke()
        n = nummer = 0
        for nummer, (_aid, laenge) in enumerate(_bearbeiten.dok_absatzlaengen(self.kennung)):
            if pos <= n + laenge:
                return nummer, n, n + laenge
            n += laenge + 1
        return nummer, n, n

    # ---- Ändern an der Auswahl -------------------------------------------------------------------------------------------------------
    def text_einfuegen(self, text: str, ohne_format: bool = False) -> None:
        """Fügt Text an der Schreibmarke ein (eine Auswahl wird ersetzt); ``ohne_format``: ohne das Zeichenformat des Umfelds."""
        self.ansicht.nach_bewegung()
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_text_einfuegen(self.kennung, text, format={} if ohne_format else None))

    def auswahl_loeschen(self) -> None:
        """Ausgewählten Text löschen."""
        self.ansicht.nach_bewegung()
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_loeschen(self.kennung))

    # ---- Nächstes Ziel wählen --------------------------------------------------------------------------------------------------------
    def tabelle_ohne_rahmen_waehlen(self) -> bool:
        """Markiert die nächste Tabelle ohne Rahmen hinter der Schreibmarke (am Ende geht es vorn weiter). → ``False``, wenn es keine gibt."""
        alle = _bearbeiten.tabellen_ohne_rahmen(self.kennung)
        if not alle:
            return False
        hier = self.auswahl_grenzen()[1]
        p, tid = next(((p, tid) for p, tid in alle if p >= hier), alle[0])
        self.bereich_waehlen(p, p)
        self.tabelle_ganz_waehlen(tid)
        self.marke_zeigen()
        return True

    def aehnlich_formatiert(self) -> list:
        """Alle Strecken (Stellen im Rohtext) mit derselben Zeichenformatierung wie das Zeichen an der Schreibmarke."""
        return _bearbeiten.aehnlich_formatiert(self.kennung)

    def naechstes_objekt_waehlen(self) -> bool:
        """Springt zum nächsten Objekt (im Text oder frei positioniert) hinter der Schreibmarke und wählt es (am Ende geht es vorn weiter)."""
        liste = _bearbeiten.objekte_nach_stelle(self.kennung)
        if not liste:
            return False
        hier = self.auswahl_grenzen()[1]
        _p, art, oid = next((x for x in liste if x[0] >= hier), liste[0])
        if art == "frei":
            self.ansicht.gewaehltes_objekt = oid
            self.freiAuswahlGeaendert.emit()
            self.ansicht.update()
        else:
            self.inline_waehlen(oid)
        self.fokus_setzen()
        return True
