"""Zeichenformat im Band „Start“: die Aktionen der Knöpfe (Formatvorlage, Schriftgröße, fett, kursiv, unterstrichen, durchgestrichen, hoch/tief, Farben)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.seitenleisten.vorlagen import FormatvorlagenBereich
from PySide6.QtGui import QColor
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
import vcl.oberflaeche.widgets.bausteine.farben as BF


class TextZeichenAktionen:
    """Aktionen der Zeichenformatierung."""
    def stilAnwenden(self, name):
        """Formatvorlage auf die Auswahl anwenden."""
        self.w.stil_anwenden(name)

    def stilVorschau(self, name, ed):
        """Stilvorschau (Überfahren der Galerie): „Fließtext“ gilt als „Standard“."""
        ed.formatvorlage_anwenden("Standard" if name == "Fließtext" else name)

    def schriftGroesser(self, k=None):
        """Bedienaktion »schrift Groesser«."""
        if self.ed: self.ed.schriftgroesse_aendern(1)

    def schriftKleiner(self, k=None):
        """Bedienaktion »schrift Kleiner«."""
        if self.ed: self.ed.schriftgroesse_aendern(-1)

    groesser = schriftGroesser

    kleiner = schriftKleiner

    def schlicht(self, k=None):
        """Bedienaktion »schlicht«: bei gewähltem WordArt, Textfeld oder Form (nicht beim Schreiben darin) alles auf die Vorgabe (``ttSchlicht``)."""
        if self.tt_ziel() and self.ed.objekttext_auswahl() is None:
            return self.ttSchlicht()
        if self.ed: self.ed.formatierung_loeschen()

    def fett(self, k=None):
        """Bedienaktion »fett«."""
        if self.ed: self.ed.fett_umschalten(not self.an_fett())

    def _zeichen_dict(self) -> dict:
        """Das wirksame Zeichenformat an der Schreibmarke als Wörterbuch (Modellnamen); in Kopf-/Fußzeile aus deren Feld."""
        if not self.ed:
            return {}
        return self.ed.zeichenformat()

    def kursiv(self, k=None):
        """Bedienaktion »kursiv«."""
        if self.ed: self.ed.kursiv_umschalten(not self.an_kursiv())

    def unter(self, k=None):
        """Bedienaktion »unter«."""
        if self.ed: self.ed.unterstrichen_umschalten(not self.an_unter())

    # Knopf „Durchgestrichen“ mit Klappe wie in der Vorlage: Durchgestrichen oder Betonungszeichen; der Knopf führt das zuletzt Gewählte aus
    _DURCH = (("durch", "Durchgestrichen", "durchgestrichen"), ("betonung", "Betonungszeichen", "betonung"))

    def durchJetzt(self, k=None):
        """Bedienaktion »durch Jetzt«."""
        self.betonung() if getattr(self, "_durch_art", "durch") == "betonung" else self.durch()

    def betonung(self, k=None):
        """Betonungszeichen (Punkt über jedem Buchstaben) an- oder ausschalten; andere Zeichen wählt das Fenster „Schriftart“."""
        if self.ed:
            self.ed._zf({"betonung": None if self.an_betonung() else "punkt"})

    def stileGalerie(self, k=None):
        """Knopf „Stile“ der Arbeitsleiste: die Galerie aller Formatvorlagen (mit Anlegen, Ändern und Löschen) unter dem Knopf."""
        band = self.w.band
        band._stile_popup(k or band.arbeitsleiste)

    def formatvorlagenBereich(self, k=None):
        """„Formatvorlagen und Formatierung“: die Liste aller Formatvorlagen in der rechten Seitenleiste (wie der Bereich der Vorlage)."""
        if not self.ed:
            return
        ausfuehren(FormatvorlagenBereich(self.w, self.w.current_editor, self.w.stil_anwenden, self.neueFormatvorlage,
                                         aktualisieren=self.formatvorlageAusAuswahl, aendern=self.formatvorlageAendern))

    def objekteWaehlen(self, k=None):
        """Springt zum nächsten Bild im Text und markiert es (dann erscheinen die Bildtools)."""
        e = self.ed
        if not e:
            return
        if e.naechstes_objekt_waehlen():
            return
        self.w.statusBar().showMessage("Im Dokument gibt es keine Bilder.", 4000)

    def zeichenumriss(self, k=None):
        """Bedienaktion »zeichenumriss«."""
        if self.ed:
            self.ed.zeichenumriss_setzen(not self.an_zeichenumriss())

    # Zeichenschattierung (Start ▸ „A“ im Kasten): graue Fläche hinter dem Text, ein/aus; Hervorheben bleibt die bunte Markierung
    SCHATTIERUNG = BF.VORGABE_SCHATTIERUNG

    def zeichenschattierung(self, k=None):
        """Bedienaktion »zeichenschattierung«."""
        if self.ed: self.ed.hervorhebung_setzen(None if self.an_zeichenschattierung() else QColor(self.SCHATTIERUNG))

    def durch(self, k=None):
        """Bedienaktion »durch«."""
        if self.ed: self.ed.durchgestrichen_umschalten(not self.an_durch())

    def hoch(self, k=None):
        """Bedienaktion »hoch«."""
        if self.ed: self.ed.hoch_tief_setzen(None if self.an_hoch() else "sup")

    def tief(self, k=None):
        """Bedienaktion »tief«."""
        if self.ed: self.ed.hoch_tief_setzen(None if self.an_tief() else "sub")

    # Menü „Groß-/Kleinschreibung“: vier Einträge; der Knopf zeigt das Symbol des zuletzt gewählten und führt ihn beim Klicken wieder aus
    _AA = (("umwandeln", "Groß-/Kleinschreibung umwandeln …", "schreibweise", "schreibweiseFenster"),
           ("umschlossen", "Eingeschlossene Zeichen …", "umschlossen", "umschlosseneZeichen"),
           ("umriss", "Zeichenumriss", "umriss", "zeichenumriss"),
           ("phonetisch", "Phonetisches Leitzeichen …", "phonetisch", "phonetischesLeitzeichen"))

    def schreibweise(self, k=None):
        """Bedienaktion »schreibweise«."""
        wahl = getattr(self, "_aa", "umwandeln")
        getattr(self, next(b for a, _t, _s, b in self._AA if a == wahl))()

    def zeichenSkalierungJetzt(self):
        """Aktuelle Zeichenskalierung in Prozent am Cursor (für den Haken im Menü Zeichen-Layout)."""
        if not self.ed:
            return 100
        return int(self._zeichen_dict().get("skalierung") or 100)

    def schriftfarbeJetzt(self, k=None):
        """Bedienaktion »schriftfarbe Jetzt«."""
        if self.ed: self.ed.textfarbe_setzen(QColor(getattr(self, "_schriftfarbe", Farbe.ROT)))

    def hervorhebenJetzt(self, k=None):
        """Bedienaktion »hervorheben Jetzt«."""
        if self.ed: self.ed.hervorhebung_setzen(QColor(getattr(self, "_marker", BF.VORGABE_MARKER)))
