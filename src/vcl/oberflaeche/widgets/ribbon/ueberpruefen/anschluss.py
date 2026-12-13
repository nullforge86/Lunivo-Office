"""Anschluss der Bedienelemente „Überprüfen“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor, verbindet deren Meldungen mit der
Statusleiste und kennt den Dokumentschutz des Dokumentfensters. ``self.w`` ist das Hauptfenster, ``self.ed`` der Editor."""
from __future__ import annotations

from writer.ueberpruefung.aktionen import (aenderungen_befehle, anzeige_befehle, ist_geschuetzt, kommentare_befehle, markup_befehle, meldungen_an,
    noten_befehle, schutz_hinweis)
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.vorschau_adapter import VorschauAdapter
from writer.funktionen.schutz import schutzsteuerung
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class UeberpruefenAnschluss:
    """Anbindung der Bedienelemente „Überprüfen“."""
    @staticmethod
    def _sym(name):
        """Das Symbol eines Menüeintrags (auch von anderen Bausteinen der Befehle genutzt)."""
        return symbole.symbolbild(name, 18)

    def _markup(self):
        """Befehle für Markierungen."""
        return markup_befehle(self._kennung(), self.w.settings, self._ue_melder()) if self.ed is not None else None

    def _anzeige(self):
        """Befehle der Anzeige."""
        return anzeige_befehle(self.ed.kennung if self.ed is not None else None, VorschauAdapter(self.w.current_tab()))

    def _kennung(self) -> int:
        """Kennung des Dokuments; vorher erfährt das Framework den aktuellen Bearbeiter (Name aus den Einstellungen)."""
        self.ed.bearbeiter_melden()
        return self.ed.kennung

    def _ue_melder(self):
        """Empfänger der Meldungen."""
        if getattr(self, "_ue_melder_objekt", None) is None:
            self._ue_melder_objekt = meldungen_an(self._ue_meldung)
        return self._ue_melder_objekt

    def _ue_meldung(self, text: str, dauer_ms: int) -> None:
        """Meldung in der Statusleiste."""
        self.w.statusBar().showMessage(text, dauer_ms)

    def _kommentare(self):
        """Befehle für Kommentare."""
        return kommentare_befehle(self._kennung(), self._ue_melder()) if self.ed is not None else None

    def _aenderungen(self):
        """Befehle für Änderungen."""
        return aenderungen_befehle(self._kennung(), self._ue_melder()) if self.ed is not None else None

    def _noten(self):
        """Befehle für Noten."""
        return noten_befehle(self._kennung()) if self.ed is not None else None

    def _schutz_wert(self) -> str | None:
        """Der Dokumentschutz des aktuellen Dokuments (``None``, ``lesen``, ``aenderungen``, ``kommentare``, ``formulare``)."""
        ed = self.ed
        return None if ed is None else schutzsteuerung.zustand(ed.kennung).art or None

    def _geschuetzt(self, *arten) -> bool:
        """Steht ein Dokumentschutz dieser Art (Überprüfen ▸ Bearbeitung einschränken), Hinweis in der Statusleiste und True."""
        if ist_geschuetzt(self._schutz_wert(), *arten):
            self.w.statusBar().showMessage(schutz_hinweis(), 4000)
            return True
        return False
