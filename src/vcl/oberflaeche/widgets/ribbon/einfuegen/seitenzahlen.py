"""Einfügen ▸ Seitenzahl: Galerie mit Seitenbildchen (Keine, Kopfzeile, Fußzeile), Fenster „Seitenzahl einfügen“, Seitennummer an der
Schreibmarke, Seitenzahlen entfernen."""
from __future__ import annotations

from writer.anbindung import vorgaben
from writer.funktionen import bearbeiten as _bearbeiten
from writer.funktionen.kopffuss import blattklappen
from vcl.oberflaeche.rendering import textfelder as F
from vcl.oberflaeche.widgets.bausteine.abstaende import SEITENZAHL_KACHEL, SEITENZAHL_SPALTEN
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.menues.vorschaubilder import leerseite_zeichner, seitenzahl_zeichner
from vcl.oberflaeche.widgets.dialoge.einfuegen import SeitenzahlDialog

_KEINE = "keine"


class EinfuegenSeitenzahlen:
    """Befehle „Seitenzahlen“ des Reiters „Einfügen“."""
    def menue_seitenzahlKlappe(self):
        """Seitenzahl wie in der Vorlage: „Keine Seitenzahl“, je fünf Seitenbildchen für Kopf- und Fußzeile (links, zentriert, rechts,
        innen, außen), darunter Einfügen …, Seitennummer an der Schreibmarke und Löschen. „außen“ und „innen“ wechseln die Seite zwischen
        geraden und ungeraden Seiten."""
        from PySide6.QtCore import QSize
        m = RasterAuswahl(self.w, spalten=SEITENZAHL_SPALTEN, groesse=QSize(*SEITENZAHL_KACHEL), beschriftet=True)
        m.kachel(_KEINE, blattklappen.GALERIE_KEINE, leerseite_zeichner()).setCheckable(False)
        abschnitt = None
        for schl, text, ort, ausr in vorgaben():
            if ort != abschnitt:
                abschnitt = ort
                m.abschnitt(blattklappen.GALERIE_ABSCHNITTE[ort])
            m.kachel(schl, text, seitenzahl_zeichner(ort, ausr)).setCheckable(False)
        m.gewaehlt.connect(lambda schl: self.seitenzahlenEntfernen() if schl == _KEINE else self._seitenzahl_vorgabe(schl))
        m.trenner()
        m.fuss(blattklappen.GALERIE_EINFUEGEN, self.seitenzahlEinfuegen, symbol="seitenzahl")
        m.fuss(blattklappen.GALERIE_AN_MARKE, self.seitennummerAnMarke, symbol="seitenzahl")
        m.fuss(blattklappen.GALERIE_LOESCHEN, self.seitenzahlenEntfernen, symbol="trash")
        return m

    def seitennummerAnMarke(self, k=None):
        """Die Seitennummer als Feld an die Schreibmarke setzen – im Text oder in der Kopf- bzw. Fußzeile, die gerade bearbeitet wird."""
        if not self.ed:
            return
        zeile = self.ed.kopffuss()
        if zeile.aktiv and zeile.im_feld:
            zeile.seitennummer_an_marke()
            return
        F.feld_einfuegen(self.ed, "PAGE", F.ergebnis("PAGE", F.kontext_sammeln(self.ed)))
        self.ed.geaendert_setzen(True)

    def _seitenzahl_vorgabe(self, schl: str) -> None:
        """Vorgegebene Seitenzahl einfügen."""
        _s, _t, ort, ausr = next(v for v in vorgaben() if v[0] == schl)
        if self.ed:
            self.ed.ansicht._befehl(lambda: _bearbeiten.seitenzahl_vorgabe_setzen(self.ed.kennung, ort, ausr))
            self.ed.pageApplied.emit()
            self._seitenzahl_zeigen()

    def _seitenzahl_zeigen(self) -> None:
        """Wird gerade die Kopf- oder Fußzeile bearbeitet, füllt sie ihre Felder neu."""
        zeile = self.ed.kopffuss()
        if zeile.aktiv:
            zeile._neu_zeigen()

    def seitenzahlEinfuegen(self, k=None):
        """Fenster „Seitenzahl einfügen“; „Übernehmen für“ entscheidet, welche Abschnitte es trifft. „Von aktueller Seite“ beginnt am
        Anfang der Seite mit der Schreibmarke einen neuen Abschnitt (wie in der Vorlage)."""
        if not self.ed:
            return
        d = SeitenzahlDialog(self.w, self.ed.abschnitt_seite())
        if d.exec():
            self.ed.seitenzahl_anwenden(d.werte())
            self._seitenzahl_zeigen()

    def seitenzahlenEntfernen(self, k=None):
        """Bedienaktion »seitenzahlen Entfernen«."""
        if not self.ed:
            return
        entfernt = [None]

        def entfernen() -> bool:
            """Seitenzahlen entfernen."""
            entfernt[0] = _bearbeiten.seitenzahlen_entfernen(self.ed.kennung)
            return bool(entfernt[0])
        self.ed.ansicht._befehl(entfernen)
        if entfernt[0] is not None or self.ed.nur_lesen():
            self.ed.pageApplied.emit()
            self._seitenzahl_zeigen()
        else:
            self.w.statusBar().showMessage("In Kopf- und Fußzeile steht keine Seitenzahl.", 4000)

    def seitenzahlKlappe(self, k=None):
        """Bedienaktion »seitenzahl Klappe«."""
        self.w.insert_page_number()
