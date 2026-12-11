"""Kopf- und Fußzeile direkt auf der Seite bearbeiten (Einfügen ▸ Kopf- und Fußzeile, Doppelklick in den Seitenrand).

    b = editor.kopffuss()                 # der Bearbeiter des Editors (wird beim ersten Aufruf angelegt)
    b.starte("kopf")                      # oder "fuss"; ``b.aktiv``, ``b.beende()``, ``b.wechseln()``, ``b.abschnitt_springen(+1)``

Geschrieben wird über das Framework direkt in die Seiteneinrichtung des Abschnitts (``writer.funktionen.ansicht.kopffusstext_*``): Tasten und Maus
der Dokumentansicht gehen dorthin, Text, Schreibmarke und Markierung zeichnet der Kern auf das Blatt, jede Änderung ist ein Schritt für
Rückgängig. Über Kopf- und Fußbereich liegen nur Bedienhilfen: gestrichelter Rahmen, Linie und Etikett; am aktiven Bereich hängen die Leiste mit
den Seitenzahl-Knöpfen und das Absatz-Symbol. Esc oder Doppelklick in den Text beenden.

Der Bearbeiter ist aus Bausteinen zusammengesetzt: ``lage.py`` (wo die Teile liegen), ``zeilenformat.py`` (Ausrichtung und Schrift der Zeile),
``seitenzahl_aktionen.py`` (was die Leiste auslöst), ``bild_aktionen.py`` (Bilder der Zeile). Hier stehen Start, Ende und Bereichswechsel. Knöpfe, Klappen und Texte beschreibt
``writer.funktionen.kopffuss``."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt, Signal
from PySide6.QtWidgets import QToolTip

from writer.funktionen import ansicht as AN
from writer.funktionen import bearbeiten as _bearbeiten
from writer.funktionen.kopffuss import blatttexte as T
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.absatz_knopf import KopfFussAbsatzKnopf
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.bild_aktionen import BildAktionenTeil
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.etikett import KopfFussEtikett
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.kopffuss_feld import KopfFussFeld
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.kopffuss_leiste import KopfFussLeiste
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.lage import LageTeil
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.linie import KopfFussLinie
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.seitenzahl_aktionen import SeitenzahlAktionenTeil
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss.zeilenformat import ZeilenformatTeil


class KopfFussBearbeiter(LageTeil, ZeilenformatTeil, SeitenzahlAktionenTeil, BildAktionenTeil, QObject):
    """Bearbeiten der Kopf- und Fußzeile direkt auf der Seite."""
    gestartet = Signal()
    beendet = Signal()

    def __init__(self, editor):
        """Baut KopfFussBearbeiter auf."""
        super().__init__(editor)
        self.ed = editor
        self.aktiv = False
        self.zone = T.ZONE_VORGABE
        self.blatt = 0
        self.felder, self.linien, self.etiketten = {}, {}, {}
        self.leiste = self.absatz = None
        editor.ansicht.installEventFilter(self)

    @property
    def im_feld(self) -> bool:
        """Wahr, solange die Schreibmarke in der Kopf- oder Fußzeile steht (dann wirken die Start-Werkzeuge auf die Zeile)."""
        return self.aktiv and AN.kopffusstext_laufend(self.ed.kennung) is not None

    @property
    def feld(self) -> KopfFussFeld | None:
        """Der Rahmen des aktiven Bereichs (``zone``); ``None``, solange noch nie gestartet."""
        return self.felder.get(self.zone)

    def _teile(self) -> list:
        """Alle Bedienteile."""
        teile = [w for z in T.ZONEN for w in (self.linien.get(z), self.felder.get(z), self.etiketten.get(z))] + [self.leiste, self.absatz]
        return [w for w in teile if w is not None]

    def _teile_bauen(self) -> None:
        """Rahmen, Linien und Etiketten anlegen."""
        flaeche = self.ed.ansicht
        for z in T.ZONEN:
            self.felder[z] = KopfFussFeld(flaeche, z)
            self.linien[z] = KopfFussLinie(flaeche)
            self.etiketten[z] = KopfFussEtikett(T.ZONENNAMEN[z], flaeche)
        self.leiste = KopfFussLeiste(flaeche, self)
        self.absatz = KopfFussAbsatzKnopf(flaeche, self)

    # ---- Start und Ende -------------------------------------------------------------------------------------------------------------------
    def starte(self, zone: str = T.ZONE_VORGABE, blatt: int | None = None) -> bool:
        """Bearbeitung beginnen."""
        ed = self.ed
        if ed.web:                                              # die Webansicht hat keine Blätter und damit keinen Kopf- und Fußbereich
            return False
        self.zone = zone if zone in T.ZONEN else T.ZONE_VORGABE
        self.blatt = self._cursor_blatt() if blatt is None else blatt
        if not self.felder:
            self._teile_bauen()
        war_aktiv, self.aktiv = self.aktiv, True
        ed.ansicht.marke_folgen = False                         # die Ansicht rollt nicht zur Schreibmarke im Text zurück
        if not war_aktiv:
            self.absatz.ausgeblendet = False
        self._schreiben()
        self._laden()
        self._platzieren()
        for w in self._teile():
            w.setVisible(not (w is self.absatz and self.absatz.ausgeblendet))
            w.raise_()
        self._ins_bild_holen()
        if not war_aktiv:
            self.gestartet.emit()
        return True

    def _schreiben(self) -> None:
        """Die Schreibmarke ans Ende der Zeile des aktiven Bereichs; Tasten und Maus der Ansicht gehen dorthin."""
        ed = self.ed
        if AN.kopffusstext_beginnen(ed.kennung, self.blatt, self.zone):
            ed.ansicht.setFocus()
            ed.ansicht.nach_bewegung()

    def beende(self) -> None:
        """Bearbeitung beenden."""
        if not self.aktiv:
            return
        self.aktiv = False
        self.ed.ansicht.marke_folgen = True
        if AN.kopffusstext_laufend(self.ed.kennung) is not None:
            self.ed.ansicht.objekttext_beenden()
        for w in self._teile():
            w.hide()
        self.ed.ansicht.update()
        self.ed.fokus_setzen()
        self.beendet.emit()

    def wechseln(self) -> None:
        """Zwischen Kopf- und Fußzeile springen: die Schreibmarke geht in die andere Zeile, Leiste und Absatz-Symbol ziehen mit."""
        if self.aktiv:
            self.starte(next(z for z in T.ZONEN if z != self.zone), self.blatt)

    def abschnitt_springen(self, schritt: int) -> bool:
        """Zur Kopf- bzw. Fußzeile des vorigen/nächsten Abschnitts; ``False``, wenn es keinen gibt."""
        ed = self.ed
        ziel = ed.abschnitt_nr() + schritt
        if ziel < 0 or ziel >= _bearbeiten.dok_abschnitte_anzahl(ed.kennung):
            return False
        absatz = _bearbeiten.dok_abschnitt_erster_absatz(ed.kennung, ziel)
        if absatz is None:
            return False
        ed.ansicht.objekttext_beenden()                         # das Blatt folgt der Schreibmarke im Text
        _bearbeiten.auswahl_setzen(ed.kennung, (absatz, 0), (absatz, 0))
        ed.ansicht.nach_bewegung()
        if self.aktiv:
            self.starte(self.zone)
        return True

    def _bereich_waehlen(self, zone: str, blatt: int) -> None:
        """Klick in den anderen Bereich oder auf ein anderes Blatt: er wird der aktive, Leiste und Absatz-Symbol ziehen dorthin."""
        self.zone, self.blatt = zone, blatt
        AN.kopffusstext_beginnen(self.ed.kennung, blatt, zone)
        self._laden()
        self._platzieren()

    # ---- Seite und Zeile ------------------------------------------------------------------------------------------------------------------
    def _cursor_blatt(self) -> int:
        """Blatt der Schreibmarke."""
        try:
            return max(0, int(self.ed._blatt_bei_y(self.ed.marken_rechteck().center().y())))
        except (AttributeError, IndexError, ValueError):
            return 0

    def _blatt_zeilen(self) -> tuple[str, str, str, str, str]:
        """(Feldname Kopf, Feldname Fuß, angezeigte Seitenzahl, Ausrichtung Kopf, Ausrichtung Fuß) des bearbeiteten Blattes."""
        return _bearbeiten.kopffuss_blatt(self.ed.kennung, self.ed.abschnitt_nr(), self.blatt)

    def _feldname(self, zone: str | None = None) -> str:
        """Dokumentfeld zur Zone."""
        kopf, fuss, _nummer, _ak, _af = self._blatt_zeilen()
        return dict(zip(T.ZONEN, (kopf, fuss)))[zone or self.zone]

    def hf(self, seite=None, zone: str | None = None):
        """Die Kopf- oder Fußzeile (Text, Ausrichtung, Zeichenformat) des bearbeiteten Blattes aus der Seiteneinrichtung."""
        seite = seite or self.ed.abschnitt_seite()
        return getattr(seite, self._feldname(zone))

    def _laden(self) -> None:
        """Etiketten und Leiste zum bearbeiteten Blatt."""
        seite = self.ed.abschnitt_seite()
        kopf, fuss, _nummer, _ak, _af = self._blatt_zeilen()
        for z, feldname in zip(T.ZONEN, (kopf, fuss)):
            self.etiketten[z].text_setzen(T.etikett(z, bool(seite.diff_even), feldname))
        self._leiste_laden(seite)

    def _leiste_laden(self, seite) -> None:
        """Die Leiste zeigt die Knöpfe, die zur aktiven Zeile passen: mit oder ohne Seitenzahl."""
        self.leiste.zahl_zeigen(T.MARKE_SEITENZAHL in self.hf(seite).text)

    def aendern(self, aendere) -> None:
        """``aendere(seite)`` auf die Einrichtung des aktuellen Abschnitts anwenden (ein Schritt für Rückgängig); danach Etiketten und Leiste neu."""
        seite = self.ed.abschnitt_seite()
        if aendere(seite) is False:
            return
        self.ed.seiteneinrichtung_geaendert(seite)
        if self.aktiv:
            self._laden()
            self._platzieren()

    def text_einfuegen(self, text: str) -> None:
        """Text (z. B. das Datum) an die Schreibmarke der Zeile setzen, die gerade bearbeitet wird; Felder in ihrer Schreibweise ({PAGE} …)
        werden Felder der Zeile."""
        if not self.aktiv:
            return
        if not self.im_feld:
            self._schreiben()
        self.ed.ansicht.einfuegen(text)
        self.ed.ansicht.setFocus()
        self._leiste_laden(self.ed.abschnitt_seite())

    def tabstopp_einfuegen(self, marke: str) -> None:
        """Den Ausrichtungstabstopp ``marke`` an die Schreibmarke der Zeile setzen."""
        self.text_einfuegen("{" + marke.strip("{}") + "}")

    def seitennummer_an_marke(self) -> None:
        """Die Seitennummer als Feld an die Schreibmarke der Zeile setzen."""
        self.text_einfuegen("{" + T.FELD_SEITE + "}")

    # ---- Maus und Tasten in der Ansicht -----------------------------------------------------------------------------------------------------
    def eventFilter(self, o, e) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        try:
            if o is not self.ed.ansicht:
                return False
            art = e.type()
            if self.aktiv and art in (QEvent.Resize, QEvent.Paint):
                self._platzieren()
            elif self.aktiv and art == QEvent.KeyPress and e.key() == Qt.Key_Escape and self.im_feld:
                self.beende()
                return True
            elif self.aktiv and art == QEvent.MouseButtonPress and e.button() == Qt.LeftButton:
                ziel = self._zone_bei(e.position())             # Klick in einen Kopf- oder Fußbereich: dort schreiben (die Ansicht setzt die Marke)
                if ziel is not None and (ziel != (self.zone, self.blatt) or not self.im_feld):
                    self._bereich_waehlen(*ziel)
            elif art == QEvent.ToolTip and not self.ed.web:
                ziel = self._zone_bei(e.pos())
                if ziel is not None:                            # über dem Kopf- oder Fußbereich: sagen, wie man ihn bearbeitet
                    QToolTip.showText(e.globalPos(), T.HINWEIS_DOPPELKLICK.format(name=T.ZONENNAMEN[ziel[0]]), self.ed.ansicht)
                    return True
            elif art == QEvent.MouseButtonDblClick and not self.ed.web:
                ziel = self._zone_bei(e.position())
                if ziel is not None and not self.aktiv:         # Doppelklick in den Seitenrand: dort bearbeiten
                    fenster = self.ed.ansicht.window()
                    if hasattr(fenster, "kopffuss_starten"):
                        fenster.kopffuss_starten(self.ed, ziel[0] == T.ZONE_VORGABE, ziel[1])
                        return True
                elif ziel is None and self.aktiv:               # Doppelklick in den Text: beenden
                    self.beende()
                    return True
        except RuntimeError:                                    # Editor beim Beenden schon abgebaut
            pass
        return False
