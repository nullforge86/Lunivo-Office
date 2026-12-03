"""Formularfelder einfügen und leeren (Textfeld, Auswahl, Datum, Kästchen, Knopf)."""
from __future__ import annotations

from vcl.qt.rendering import textfelder as FO
from vcl.qt.widgets.dialoge.einfuegen import FormFeldDialog


class PruefenFormular:
    def _form_dialog(self, art: str):
        if not self.ed:
            return
        d = FormFeldDialog(self.w, art)
        if d.exec():
            m = d.meta()
            FO.formularfeld_einfuegen(self.ed, m)
            if art == "kasten" and m.beschriftung:
                self.ed.text_einfuegen(" " + m.beschriftung)

    def formTextfeld(self, k=None): self._form_dialog("text")

    def formAuswahl(self, k=None): self._form_dialog("auswahl")

    def formDatum(self, k=None): self._form_dialog("datum")

    def formKasten(self, k=None): self._form_dialog("kasten")

    def formKnopf(self, k=None): self._form_dialog("knopf")

    def formLeeren(self, k=None):
        if self.ed:
            n = FO.alle_zuruecksetzen(self.ed)
            self.w.statusBar().showMessage(f"{n} Formularfeld{'er' if n != 1 else ''} zurückgesetzt.", 4000)
