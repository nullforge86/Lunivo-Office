"""Formularfelder einfügen und leeren (Textfeld, Auswahl, Datum, Kästchen, Knopf)."""
from __future__ import annotations

from vcl.oberflaeche.rendering import textfelder as FO
from vcl.oberflaeche.widgets.dialoge.einfuegen import FormFeldDialog
from vcl.oberflaeche.widgets.dialoge.ueberpruefen import KennwortDialog
from writer.funktionen.schutz import schutzsteuerung as zustand, schutztexte as texte


class PruefenFormular:
    """Befehle zum Einfügen von Formularfeldern."""
    def _form_dialog(self, art: str):
        """Dialog für ein Formularfeld öffnen und das Feld einfügen."""
        if not self.ed:
            return
        d = FormFeldDialog(self.w, art)
        if d.exec():
            m = d.meta()
            FO.formularfeld_einfuegen(self.ed, m)
            if art == "kasten" and m.beschriftung:
                self.ed.text_einfuegen(" " + m.beschriftung)

    def formTextfeld(self, k=None):
        """Bedienaktion »form Textfeld«."""
        self._form_dialog("text")

    def formAuswahl(self, k=None):
        """Bedienaktion »form Auswahl«."""
        self._form_dialog("auswahl")

    def formDatum(self, k=None):
        """Bedienaktion »form Datum«: Feld sofort einfügen, Kalender am Feld statt Seitenleiste."""
        if self.ed:
            FO.datumsfeld_einfuegen(self.ed)

    def formKasten(self, k=None):
        """Bedienaktion »form Kasten«."""
        self._form_dialog("kasten")

    def formKnopf(self, k=None):
        """Bedienaktion »form Knopf«."""
        self._form_dialog("knopf")

    def formOptionen(self, k=None):
        """„Formularfeld-Optionen“: das Feld an der Schreibmarke im Fenster des Feldes bearbeiten."""
        treffer = FO.feld_bei_marke(self.ed) if self.ed else None
        if treffer is None:
            return
        d = FormFeldDialog(self.w, treffer.feld.art, treffer.feld)
        if d.exec():
            FO.feld_aendern(self.ed, treffer, d.meta())

    def formSchattierung(self, k=None):
        """„Formularfeld-Schattierung“: die Felder hell hinterlegen oder die Hinterlegung entfernen."""
        if self.ed:
            FO.schattierung_setzen(self.ed, not FO.schattierung_an(self.ed))

    def formSchuetzen(self, k=None):
        """„Formular schützen“: nur noch Formularfelder ausfüllen lassen, ein zweiter Aufruf hebt den Schutz wieder auf."""
        if not self.ed:
            return
        kennung = self.ed.kennung
        if zustand.zustand(kennung).art == "formulare":
            kennwort = ""
            if zustand.zustand(kennung).mit_kennwort:
                d = KennwortDialog(self.w, neu=False)
                if not d.exec():
                    return
                kennwort = d.ergebnis()
            meldung = zustand.beenden(kennung, kennwort) or texte.BEENDET
        else:
            d = KennwortDialog(self.w, neu=True)
            if not d.exec():
                return
            z = zustand.zustand(kennung)
            meldung = zustand.starten(kennung, "formulare", d.ergebnis(), z.formate, z.vorlagen)
        self.w.statusBar().showMessage(meldung, 5000)

    def formLeeren(self, k=None):
        """Bedienaktion »form Leeren«."""
        if self.ed:
            n = FO.alle_zuruecksetzen(self.ed)
            self.w.statusBar().showMessage(f"{n} Formularfeld{'er' if n != 1 else ''} zurückgesetzt.", 4000)
