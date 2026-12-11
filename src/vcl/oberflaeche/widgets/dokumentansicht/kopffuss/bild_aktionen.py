"""Bilder in Kopf- und Fußzeile: ein Bild aus einer Datei frei platziert in die Zeile legen, die gerade bearbeitet wird.

Das Bild wird ein freies Objekt des Dokuments, das auf jedem Blatt des Abschnitts steht (Befehl über ``writer``). Nach dem Einfügen endet die
Textbearbeitung und das Bild ist ausgewählt: Verschieben, Größe ändern und Löschen gehen wie bei jedem frei platzierten Bild."""
from __future__ import annotations

from PySide6.QtGui import QImage

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import mm_zu_px
from vcl.oberflaeche.widgets.bausteine.abstaende import KOPFFUSS_BILD_HOEHE_MM


class BildAktionenTeil:
    """Baustein des ``KopfFussBearbeiter``: Bilder der Zeile."""

    def bild_einfuegen(self, pfad: str) -> bool:
        """Das Bild der Datei in die aktive Zeile legen (höchstens ``KOPFFUSS_BILD_HOEHE_MM`` hoch, Seitenverhältnis bleibt). ``False``: kein lesbares Bild."""
        try:
            with open(pfad, "rb") as datei:
                roh = datei.read()
        except OSError:
            return False
        bild = QImage()
        if not bild.loadFromData(roh):
            return False
        breite, hoehe = float(bild.width()), float(bild.height())
        hoechstens = mm_zu_px(KOPFFUSS_BILD_HOEHE_MM)
        if hoehe > hoechstens:
            breite, hoehe = breite * hoechstens / hoehe, hoechstens
        ed = self.ed
        abschnitt, zone = ed.abschnitt_nr(), self.zone
        ergebnis = []

        def befehl() -> bool:
            """Bild in die Zeile einfügen."""
            ergebnis.append(_bearbeiten.kopffuss_bild_einfuegen(ed.kennung, abschnitt, zone, breite, hoehe, roh))
            return ergebnis[0] is not None
        if not ed.ansicht._befehl(befehl) or ergebnis[0] is None:
            return False
        ed.pageApplied.emit()
        self.beende()                                           # das Bild liegt auf dem Blatt: jetzt ist es zu sehen und lässt sich fassen
        ed.ansicht.gewaehltes_objekt = ergebnis[0]
        ed.ansicht.update()
        ed.freiAuswahlGeaendert.emit()
        return True

    def bilder(self, zone: str | None = None) -> tuple[int, ...]:
        """Die Ids der Bilder in der Kopf- bzw. Fußzeile des Abschnitts an der Schreibmarke."""
        return _bearbeiten.kopffuss_bilder(self.ed.kennung, self.ed.abschnitt_nr(), zone or self.zone)
