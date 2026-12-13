"""TextAbsatzBefehle: fachlich abgegrenzte Bandbefehle."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten
from PySide6.QtCore import QSize, Qt  # noqa: F401
from PySide6.QtGui import QColor, QFont  # noqa: F401
from PySide6.QtWidgets import QMenu, QMessageBox  # noqa: F401
from vcl.oberflaeche.rendering.formen.flaechen import Linie  # noqa: F401
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.menues.auswahl import RahmenMenue
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl  # noqa: F401
from vcl.oberflaeche.widgets.bausteine.farben import Farbe  # noqa: F401
from vcl.oberflaeche.widgets.dialoge.dokument import SortierenDialog
from vcl.oberflaeche.widgets.dialoge.listen import ListenDialog
from vcl.oberflaeche.widgets.dialoge.listen import aufzaehlungen, kachel_bild, nummerierungen
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
import vcl.oberflaeche.schrift as S
from vcl.oberflaeche.widgets.dialoge.formatierung import RahmenSchattierungDialog

ZEILENABSTAENDE = (1.0, 1.5, 2.0, 2.5, 3.0)


class TextAbsatzBefehle:
    """Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt."""

    # Bei gewähltem WordArt, Textfeld oder Form wirken Liste, Einzug, „Verteilt“ und „Sortieren“ auf deren Text (Texttools ▸ ``tt…``)
    def punkte(self, k=None):
        """Bedienaktion »punkte«."""
        if self.tt_ziel():
            return self.ttPunkte()
        if self.ed: self.ed.liste_umschalten("bullet")

    def an_punkte(self):
        """Schaltzustand von »punkte«: Wahr, wenn eingeschaltet."""
        if self.tt_ziel():
            return self.an_ttPunkte()
        l = self.ed.liste_an_marke() if self.ed else None
        return bool(l) and l.stil in ("disc", "circle", "square")

    def zahlen(self, k=None):
        """Bedienaktion »zahlen«."""
        if self.tt_ziel():
            return self.ttZahlen()
        if self.ed: self.ed.liste_umschalten("number")

    def an_zahlen(self):
        """Schaltzustand von »zahlen«: Wahr, wenn eingeschaltet."""
        if self.tt_ziel():
            return self.an_ttZahlen()
        l = self.ed.liste_an_marke() if self.ed else None
        return bool(l) and l.stil == "dezimal"

    def _listenraster(self, art: str, titel: str) -> RasterAuswahl:
        """Auswahl der Aufzählungs- bzw. Nummerierungsarten: dieselben Kacheln und Listen wie im Fenster „Nummerierung und Aufzählungszeichen“."""
        arten = aufzaehlungen() if art == "bullet" else nummerierungen()
        aktuell = self.ed.liste_spec() if self.ed else None
        r = RasterAuswahl(self.w, titel=titel, spalten=4, groesse=QSize(96, 68))
        r.kachel("keine", "Keine", kachel_bild(None, QSize(96, 68)), aktuell=aktuell is None)
        for i, spec in enumerate(arten):
            r.kachel(str(i), "", kachel_bild(spec, QSize(96, 68)), aktuell=aktuell == spec)
        r.gewaehlt.connect(lambda k: self._liste_setzen(None if k == "keine" else arten[int(k)]))
        r.fuss("Weitere Aufzählungszeichen …" if art == "bullet" else "Weitere Nummerierungen …",
               lambda: self.listeDialog("aufzaehlung" if art == "bullet" else "nummerierung"))
        return r

    def _liste_setzen(self, spec) -> None:
        """Listenart auf die Auswahl anwenden."""
        if self.ed:
            self.ed.liste_setzen(spec)

    def listeDialog(self, seite: str = "aufzaehlung"):
        """Fenster „Nummerierung und Aufzählungszeichen“ (Baukasten); das Ergebnis gilt für den Absatz an der Schreibmarke."""
        if not self.ed:
            return
        d = ListenDialog(self.w, self.ed.liste_spec(), seite=seite)
        if ausfuehren(d):
            self.ed.liste_setzen(d.ergebnis())

    def menue_aufzaehlungKlappe(self):
        """Auswahlraster der Aufzählungszeichen."""
        return self._listenraster("bullet", "Aufzählungszeichen")

    def menue_nummerierungKlappe(self):
        """Auswahlraster der Nummerierungen."""
        return self._listenraster("number", "Nummerierung")

    def einzugMehr(self, k=None):
        """Bedienaktion »einzug Mehr«."""
        if self.tt_ziel():
            return self.ttEinzugMehr()
        if self.ed: self.ed.einzug_aendern(10)

    def einzugWeniger(self, k=None):
        """Bedienaktion »einzug Weniger«."""
        if self.tt_ziel():
            return self.ttEinzugWeniger()
        if self.ed: self.ed.einzug_aendern(-10)

    def einzugGenau(self, k=None):
        """Bedienaktion »einzug Genau«."""
        self.w.paragraph_dialog()

    def ebeneHoeher(self, k=None):
        """Bedienaktion »ebene Hoeher«."""
        if self.ed: self.ed.listenebene_aendern(1)

    def ebeneTiefer(self, k=None):
        """Bedienaktion »ebene Tiefer«."""
        if self.ed: self.ed.listenebene_aendern(-1)

    def links(self, k=None):
        """Bedienaktion »links«."""
        if self.ed: self.ed.ausrichtung_setzen(Qt.AlignLeft)

    def an_links(self):
        """Schaltzustand von »links«: Wahr, wenn eingeschaltet."""
        return bool(self.ed) and self.ed.absatzformat().get("ausrichtung", "links") == "links"

    def mitte(self, k=None):
        """Bedienaktion »mitte«."""
        if self.ed: self.ed.ausrichtung_setzen(Qt.AlignHCenter)

    def an_mitte(self):
        """Schaltzustand von »mitte«: Wahr, wenn eingeschaltet."""
        return bool(self.ed) and self.ed.absatzformat().get("ausrichtung") == "mitte"

    def rechts(self, k=None):
        """Bedienaktion »rechts«."""
        if self.ed: self.ed.ausrichtung_setzen(Qt.AlignRight)

    def an_rechts(self):
        """Schaltzustand von »rechts«: Wahr, wenn eingeschaltet."""
        return bool(self.ed) and self.ed.absatzformat().get("ausrichtung") == "rechts"

    def block(self, k=None):
        """Bedienaktion »block«."""
        if self.ed: self.ed.ausrichtung_setzen(Qt.AlignJustify)

    def an_block(self):
        """Schaltzustand von »block«: Wahr, wenn eingeschaltet."""
        return bool(self.ed) and self.ed.absatzformat().get("ausrichtung") == "block" and not self.an_verteilt()

    def menue_zeilenabstandKlappe(self):
        """Menü des Zeilenabstands."""
        m = MenueListe()
        for f in ZEILENABSTAENDE:                                   # wie in der Vorlage; alles andere im Fenster Absatz (dort auch „Tabstopps …“)
            m.eintrag(f"{f:g}".replace(".", ","), lambda f=f: self.ed and self.ed.zeilenabstand_setzen(f))
        m.eintrag("Mehr …", self.w.paragraph_dialog)
        return m

    def steuerzeichenZeigen(self, k=None):
        """Bedienaktion »steuerzeichen Zeigen«."""
        self.w.a_marks.toggle() if hasattr(self.w, "a_marks") else None

    def an_steuerzeichenZeigen(self):
        """Schaltzustand von »steuerzeichen Zeigen«: Wahr, wenn eingeschaltet."""
        return self.w.marks_on


    # ==== Start: weitere Absatz-/Zeichenbefehle ==================================================================

    def verteilt(self, k=None):
        """Bedienaktion »verteilt«: im Text eines gewählten Objekts die eigene Ausrichtung „verteilt“, im Fließtext Blocksatz."""
        if self.tt_ziel():
            return self.ttVerteilt()
        if self.ed: self.ed.ausrichtung_setzen(Qt.AlignJustify)

    def an_verteilt(self):
        """Schaltzustand von »verteilt«: Wahr, wenn der Text des gewählten Objekts verteilt ausgerichtet ist."""
        return bool(self.tt_ziel()) and self.an_ttVerteilt()

    def formatUebertragen(self, k=None):
        """Bedienaktion »format Uebertragen«."""
        e = self.ed
        if not e:
            return
        if getattr(self, "_pinsel", None) is None:
            self._pinsel = e.format_aufnehmen()
            self.w.lbl_msg.setText("Format aufgenommen — jetzt Text markieren, um es zu übertragen.")
        else:
            e.format_uebertragen(self._pinsel)
            self._pinsel = None
            self.w.lbl_msg.setText("Format übertragen.")

    def an_formatUebertragen(self):
        """Schaltzustand von »format Uebertragen«: Wahr, wenn eingeschaltet."""
        return getattr(self, "_pinsel", None) is not None

    def sortieren(self, k=None):
        """Sortiert die markierten Absätze (ohne Markierung das ganze Dokument); „Text sortieren“ fragt Schlüssel, Typ und Richtung,
        „Option …“ Feldtrenner, Groß-/Kleinschreibung und Sortiersprache."""
        if self.tt_ziel():
            return self.ttSortieren()
        e = self.ed
        if not e:
            return
        paare = _bearbeiten.dok_sortierbare_absaetze(e.kennung)    # die Absätze der Auswahl, ohne Auswahl alle des ersten Textflusses
        ids = [i for i, _text in paare]
        if len(ids) < 2:
            self.w.statusBar().showMessage("Zum Sortieren braucht es mindestens zwei Absätze außerhalb von Tabellen.", 5000)
            return
        texte = [text for _i, text in paare]
        d = SortierenDialog(self.w, texte)
        if not ausfuehren(d):
            return
        ordnung = S.reihenfolge(texte, **d.werte())
        e.ansicht._befehl(lambda: _bearbeiten.aenderung_absaetze_umstellen(e.kennung, ids, ordnung))

    def menue_absatzSchattierung(self):
        """Farbpalette der Absatzschattierung."""
        def setze(c):
            """Schattierung auf den Absatz anwenden."""
            self.ed.absatzschatten_setzen(c.name() if c else None)
        return self._farbmenue(setze, "Keine Schattierung", pipette=False)


    _rahmen_stil = Linie(Farbe.SCHWARZ, 0.75, "einfach")          # Linie, die ein neuer Rahmen aus dem Menü bekommt

    def menue_absatzRahmen(self):
        """Menü der Absatzrahmen."""
        m = RahmenMenue(self.w, innen="h", mehr=self.absatzRahmen)
        m.gewaehlt.connect(lambda _s, k: self._rahmen_seite(k))
        return m

    def _rahmen_seite(self, schluessel: str) -> None:
        """Eintrag des Rahmen-Menüs: einzelne Seiten ein-/ausschalten, alle, außen oder keine."""
        if not self.ed:
            return
        aktuell = self.ed.absatzrahmen()
        seiten = set(aktuell.seiten) if aktuell else set()
        if schluessel == "kein":
            seiten = set()
        elif schluessel == "alle":
            seiten = set("tblrh")
        elif schluessel == "aussen":
            seiten = set("tblr")
        else:
            k = {"unten": "b", "oben": "t", "links": "l", "rechts": "r", "innen_h": "h"}[schluessel]
            seiten ^= {k}
        basis = aktuell or self._rahmen_stil
        self.ed.absatzrahmen_setzen(basis.mit_seiten("".join(seiten)).text() if seiten else None)

    def absatzRahmen(self, k=None, seite: str = "rahmen"):
        """Fenster „Rahmen und Schattierung“ (Reiter Rahmen · Seitenrand · Schattierung); ``seite`` wählt den Reiter."""
        if not self.ed:
            return
        fuell, muster = self.ed.absatzschatten()
        alt_rand = self.ed.page.border
        d = RahmenSchattierungDialog(self.w, rahmen=self.ed.absatzrahmen(), fuell=fuell, muster=muster, seitenrand=alt_rand,
                                     fuer=["Absatz"], seite=seite)
        if not ausfuehren(d):
            return
        linie = d.rahmen()
        if linie is not None:
            self._rahmen_stil = linie.mit_seiten("tblr")
        self.ed.absatzrahmen_setzen(linie.text() if linie is not None else None)
        self.ed.absatzschatten_setzen(*d.schattierung())
        if d.seitenrand() != alt_rand:
            self._seite_aendern(border=d.seitenrand())
