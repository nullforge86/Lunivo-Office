"""Aktionen der Knöpfe im Reiter „Seitenlayout“: Ränder, Spalten, Papier, Ausrichtung, Thema, Zeilennummern, Silbentrennung, Textrichtung,
Absatzabstand. Die festen Werte und die Zustände stehen Qt-frei in ``writer/werkzeugleisten/seitenlayout``."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class SeitenlayoutAktionen:
    # ---- Ränder ------------------------------------------------------------------------------------------------------------------------
    """Bedienaktionen des Reiters „Seitenlayout“."""
    def w_setzeRandVorgabe(self, k, art):
        """Randvorgabe anwenden."""
        o, u, l, r = self.RAND[art]
        self.w.set_margins(o, u, l, r)

    def randVorgabeWaehlen(self, art):
        """Randvorgabe wählen."""
        self.w_setzeRandVorgabe(None, art)

    def setzeRaender(self, oben, unten, links, rechts):
        """Seitenränder setzen."""
        self.w.set_margins(oben, unten, links, rechts)

    def seitenraender(self, k=None, *_):
        """Bedienaktion »seitenraender«."""
        self.w.page_setup()

    seitenraenderRahmen = seitenraender

    # ---- Spalten (Seitenansicht, Druck, PDF; die Bearbeitungsansicht bleibt einspaltig) ----------------------------------------------
    def spaltenSetzen(self, k=None, n=1):
        """Bedienaktion »spalten Setzen«."""
        self.w._page_change(lambda p: setattr(p, "spalten", int(n)))
        self.w.statusBar().showMessage("Eine Spalte." if int(n) == 1 else f"{int(n)} Spalten.", 4000)

    def spalten(self, k=None):
        """Bedienaktion »spalten«."""
        self.w.page_setup()

    def spaltenumbruch(self, k=None):
        """Der Text danach beginnt in der nächsten Spalte (bei einer Spalte: auf der nächsten Seite)."""
        if self.ed:
            self.ed.spaltenumbruch_einfuegen()

    # ---- Papier und Ausrichtung ----------------------------------------------------------------------------------------------------------
    def w_setzePapier(self, k, art):
        """Papierformat setzen."""
        b, h = self.PAPIER[art]
        self.w._page_change(lambda p: (setattr(p, "width_mm", min(b, h) if not p.landscape else max(b, h)),
                                       setattr(p, "height_mm", max(b, h) if not p.landscape else min(b, h))))

    def w_setzeQuer(self, k=None, quer=True):
        """Hochformat (False) oder Querformat (True) für den Abschnitt am Zeiger."""
        if self.w.current_tab():
            self.w.set_orientation(bool(quer))

    def querformat(self, k=None):
        """Bedienaktion »querformat«."""
        t = self.w.current_tab()
        if t:
            self.w.set_orientation(not t.editor.abschnitt_seite().landscape)

    def papierformatFenster(self, k=None):
        """Bedienaktion »papierformat Fenster«."""
        self.w.page_setup()

    # ---- Thema ---------------------------------------------------------------------------------------------------------------------------
    def w_setzeThema(self, k, wahl):
        """Farbschema der Oberfläche setzen."""
        self.w.set_theme(wahl)

    # ---- Zeilennummern -------------------------------------------------------------------------------------------------------------------
    def zeilennummernArt(self, k=None, art=""):
        """``art``: None = keine, "" = fortlaufend, "seite" = jede Seite neu."""
        if not self.ed:
            return
        self.ed.zeilennummern_setzen(art is not None, art or "")

    def zeilennummernUnterdruecken(self, k=None):
        """Der Absatz an der Schreibmarke (oder die markierten) bekommt keine Zeilennummern — oder wieder welche."""
        if not self.ed:
            return
        self.ed.absatz_option_setzen("ohne_zeilennr", not self._ohne_zeilennr())

    def zeilennummern(self, k=None):
        """Bedienaktion »zeilennummern«."""
        if self.ed:
            self.ed.zeilennummern_setzen(not self.ed.page.zeilennummern)
            self.ed.geaendert_setzen(True)

    # ---- Absatzabstand -------------------------------------------------------------------------------------------------------------------
    def absatzabstand(self, k=None):
        """Bedienaktion »absatzabstand«."""
        if not self.ed:
            return
        m = MenueListe()
        for text, vor, nach in self.ABSATZABSTAND:
            m.eintrag(text, lambda v=vor, n=nach: self._abstand_setzen(v, n))
        self._popup(m)

    def _abstand_setzen(self, vor, nach):
        """Absatzabstand setzen."""
        e = self.ed
        if _bearbeiten.auswahl(e.kennung).leer:                                   # ohne Markierung: ganzes Dokument
            ids = [aid for aid, _laenge in _bearbeiten.dok_absatzlaengen(e.kennung)]
            e.ansicht._befehl(lambda: _bearbeiten.aenderung_absatzformat_anwenden(e.kennung, {"abstand_vor": vor / 0.75 or None, "abstand_nach": nach / 0.75 or None}, absatz_ids=ids))
        else:
            e.absatzabstand_setzen(vor, nach)

    # ---- Silbentrennung ------------------------------------------------------------------------------------------------------------------
    def silbentrennung(self, k=None):
        """Bedienaktion »silbentrennung«."""
        if not self.ed:
            return
        pg = self.ed.abschnitt_seite()
        sprache = self.w.settings.get("silben/sprache", "de_DE")
        if not _bearbeiten.silbentrennung_verfuegbar(sprache):
            self.w.statusBar().showMessage("Silbentrennung braucht das Paket „pyphen“ (pip install pyphen).", 6000)
            return
        pg.silbentrennung = not pg.silbentrennung
        pg.silben_sprache = sprache
        self.ed.seiteneinrichtung_geaendert(pg)
        self.w.statusBar().showMessage(
            "Silbentrennung an — in Seitenansicht, Druck und PDF; die Bearbeitungsansicht zeigt keine Trennstriche."
            if pg.silbentrennung else "Silbentrennung aus.", 6000)

    # ---- Textrichtung und Zeilenumbruch --------------------------------------------------------------------------------------------------
    def textrichtung(self, k=None):
        """Bedienaktion »textrichtung«."""
        if self.ed:
            self.ed.rtl_umschalten()

    def textrichtungLinks(self, k=None):
        """Bedienaktion »textrichtung Links«."""
        if self.ed and self.an_textrichtung():
            self.ed.rtl_umschalten()

    def textrichtungRechts(self, k=None):
        """Bedienaktion »textrichtung Rechts«."""
        if self.ed and not self.an_textrichtung():
            self.ed.rtl_umschalten()

    def zeilenumbruch(self, k=None):
        """Zeilenumbruch ohne neuen Absatz (Umschalt+Enter)."""
        if self.ed:
            self.ed.klartext_einfuegen(" ")

    textflussumbruch = zeilenumbruch                       # „Textflussumbruch“ (Umschalt+Enter) ist bei Lunivo der Zeilenumbruch
