"""Dokumentschutz in der Bearbeitungssitzung: setzen und beenden, jede Operation daran messen, Absätze zum Bearbeiten freigeben."""
from __future__ import annotations

import core.dokument.schutz as S
from core.bearbeitung.protokoll import BearbeitungsFehler, schritt
from core.dokument import absaetze_in


class SchutzTeil:
    """Dokumentschutz und Änderungsverfolgung der Sitzung."""
    _nachverfolgen = False
    _schutz_grenze = 0                      # so viele Schritte des Verlaufs stammen aus der Zeit vor dem Schutz
    bei_ablehnung = None                    # ``f(meldung)``: der Schutz hat eine Änderung abgewiesen

    @property
    def schutz(self) -> S.Schutz:
        """Aktuelle Schutzeinstellung des Dokuments."""
        return S.von_dokument(self.dokument)

    @property
    def nachverfolgen(self) -> bool:
        """Änderungen nachverfolgen; unter dem Schutz „Nachverfolgte Änderungen“ lässt es sich nicht abstellen."""
        return self._nachverfolgen or self.schutz.art == S.AENDERUNGEN

    @nachverfolgen.setter
    def nachverfolgen(self, an: bool) -> None:
        """Änderungsverfolgung ein- oder ausschalten."""
        self._nachverfolgen = bool(an)

    def schutz_starten(self, art: str, kennwort: str = "", formate: bool = False, vorlagen: tuple = ()) -> None:
        """Dokumentschutz einer Art starten, optional mit Kennwort."""
        if self.schutz.art:
            raise BearbeitungsFehler("Der Dokumentschutz läuft schon.")
        if art and art not in S.ARTEN:
            raise BearbeitungsFehler("Diese Art des Schutzes gibt es nicht.")
        neu = S.Schutz(art, bool(formate), tuple(vorlagen), S.kennwort_erzeugen(kennwort) if art else {})
        self._schutz_ablegen(neu)

    def schutz_beenden(self, kennwort: str = "") -> None:
        """Beendet den Dokumentschutz; die Beschränkung der Formatvorlagen bleibt, bis man sie selbst abstellt."""
        alt = self.schutz
        if not S.kennwort_passt(alt.kennwort, kennwort):
            raise BearbeitungsFehler("Das Kennwort stimmt nicht.")
        self._schutz_ablegen(S.Schutz("", alt.formate, alt.vorlagen))

    def formatschutz_setzen(self, an: bool, vorlagen: tuple = ()) -> None:
        """Formatierungsschutz setzen, mit erlaubten Vorlagen."""
        alt = self.schutz
        if alt.art:
            raise BearbeitungsFehler("Während der Dokumentschutz läuft, bleibt die Beschränkung der Formatierung unverändert.")
        self._schutz_ablegen(S.Schutz("", bool(an), tuple(vorlagen)))

    def _schutz_ablegen(self, neu: S.Schutz) -> None:
        """Der Schutz steht nicht im Rückgängig-Verlauf: sonst wäre er mit „Rückgängig“ ohne Kennwort aufgehoben."""
        if neu.aktiv:
            self.dokument.eigenschaften[S.SCHLUESSEL] = S.als_angaben(neu)
        else:
            self.dokument.eigenschaften.pop(S.SCHLUESSEL, None)
        self._schutz_grenze = self.verlauf_laenge
        self.ausserhalb_des_verlaufs_geaendert("Dokumentschutz", "meta")

    @schritt("Bearbeitbare Bereiche", "format")
    def bereiche_freigeben(self, an: bool) -> None:
        """Die Absätze der Auswahl dürfen trotz Schutz bearbeitet werden (``an``) oder nicht mehr."""
        if self.schutz.art:
            raise BearbeitungsFehler("Bearbeitbare Bereiche legt man fest, solange kein Dokumentschutz läuft.")
        reihenfolge = self.dokument.reihenfolge()
        a, b = sorted((reihenfolge[self.auswahl.anker.absatz_id], reihenfolge[self.auswahl.kopf.absatz_id]))
        for absatz in [x for x in self.dokument.absaetze() if a <= reihenfolge[x.id] <= b]:
            neu = dict(absatz.format)
            if an:
                neu[S.FREI] = True
            else:
                neu.pop(S.FREI, None)
            self._attr(absatz, "format", neu)
            self._beruehrt(absatz.id)

    def freie_absaetze(self) -> tuple[int, ...]:
        """Ids der freigegebenen Absätze in Dokumentreihenfolge."""
        return tuple(a.id for abschnitt in self.dokument.abschnitte for a in absaetze_in(abschnitt.bloecke) if a.format.get(S.FREI))

    @schritt("Bearbeitbare Bereiche", "format")
    def freigaben_entfernen(self) -> None:
        """Alle bearbeitbaren Bereiche aufheben."""
        if self.schutz.art:
            raise BearbeitungsFehler("Bearbeitbare Bereiche legt man fest, solange kein Dokumentschutz läuft.")
        for absatz in [a for a in self.dokument.absaetze() if a.format.get(S.FREI)]:
            neu = dict(absatz.format)
            neu.pop(S.FREI, None)
            self._attr(absatz, "format", neu)
            self._beruehrt(absatz.id)

    # ---- Abnahme -------------------------------------------------------------------------------------------------
    def _ablehnen(self, grund: str) -> None:
        """Ablehnung mit Begründung an den Rückruf melden."""
        if self.bei_ablehnung is not None:
            self.bei_ablehnung(grund)
        raise BearbeitungsFehler(grund)

    def _vor_operation(self, name: str) -> None:
        """Vor einer Operation prüfen, ob der Schutz sie verbietet."""
        grund = S.operation_verboten(self.schutz, name)
        if grund:
            self._ablehnen(grund)

    def _vor_uebernahme(self, offen) -> None:
        """Vor der Übernahme eines Schrittes prüfen, ob der Schutz ihn verbietet."""
        s = self.schutz
        grund = S.schritt_verboten(s, self.dokument, offen) if s.aktiv else ""
        if grund:
            self._ablehnen(grund)

    def rueckgaengig(self) -> bool:
        """Unter Schutz geht „Rückgängig“ nur für Schritte, die seit seinem Beginn erlaubt waren."""
        if self.schutz.art and self.verlauf_laenge <= self._schutz_grenze:
            if self.bei_ablehnung is not None:
                self.bei_ablehnung(S.MELDUNG_RUECKGAENGIG)
            return False
        return super().rueckgaengig()
