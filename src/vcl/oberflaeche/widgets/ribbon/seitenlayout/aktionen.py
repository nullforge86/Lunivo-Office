"""Aktionen der Knöpfe im Reiter „Seitenlayout“: Ränder, Spalten, Papier, Ausrichtung, Thema, Genko, Zeilennummern, Silbentrennung, Textrichtung,
Absatzabstand. Die festen Werte und die Zustände stehen in ``writer/werkzeugleisten/seitenlayout``."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.dialoge.seite import GenkoDialog, TextrichtungDialog, ZeilennummernDialog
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

    # ---- Genko --------------------------------------------------------------------------------------------------------------------------
    def genkoEinstellung(self, k=None):
        """Fenster „Genko-Einstellung“: Kästchenraster, Papierformat und Ausrichtung des Abschnitts am Zeiger in einem Schritt."""
        if not self.ed:
            return
        p = self.ed.page
        d = GenkoDialog(self.w, p.genko, p.width_mm, p.height_mm, formate=self.GENKO_FORMATE, standard=self.GENKO_STANDARD, arten=self.GENKO_ARTEN,
                        farbe=self.GENKO_FARBE, papier=self.GENKO_PAPIER)
        if d.exec():
            e = d.ergebnis()
            self.ed.genko_setzen(e["genko"], e["breite_mm"], e["hoehe_mm"])

    def _ohne_genko(self) -> bool:
        """Wahr, wenn der Abschnitt am Zeiger kein Genko-Raster hat. Mit Raster sind Ränder, Ausrichtung, Größe, Textrichtung, Wasserzeichen und
        Leere Seite wie in der Vorlage grau: das Raster legt die Textfläche fest (Papier und Ausrichtung stellt die Genko-Einstellung selbst ein)."""
        return not (self.ed and self.ed.page.genko)

    def kann_klappe_raenderKlappe(self) -> bool:
        """Wahr, wenn »klappe ränder« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    def kann_setzeRaender(self) -> bool:
        """Wahr, wenn die Randfelder im Band derzeit gelten (ohne Genko)."""
        return self._ohne_genko()

    def kann_klappe_ausrichtungKlappe(self) -> bool:
        """Wahr, wenn »klappe ausrichtung« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    def kann_klappe_groesseKlappe(self) -> bool:
        """Wahr, wenn »klappe größe« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    def kann_klappe_textrichtungKlappe(self) -> bool:
        """Wahr, wenn »klappe textrichtung« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    def kann_klappe_wasserzeichenKlappe(self) -> bool:
        """Wahr, wenn »klappe wasserzeichen« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    def kann_leereSeite(self) -> bool:
        """Wahr, wenn »leere Seite« derzeit möglich ist (ohne Genko)."""
        return self._ohne_genko()

    # ---- Zeilennummern -------------------------------------------------------------------------------------------------------------------
    def zeilennummernArt(self, k=None, art=""):
        """``art``: None = keine, "" = fortlaufend, "seite" = jede Seite neu, "abschnitt" = jeden Abschnitt neu."""
        if not self.ed:
            return
        self.ed.zeilennummern_setzen(art is not None, art or "")

    def zeilennummernUnterdruecken(self, k=None):
        """Der Absatz an der Schreibmarke (oder die markierten) bekommt keine Zeilennummern — oder wieder welche."""
        if not self.ed:
            return
        self.ed.absatz_option_setzen("ohne_zeilennr", not self._ohne_zeilennr())

    def zeilennummernLeereVerstecken(self, k=None):
        """Leere Zeilen bekommen keine Zeilennummer und zählen nicht mit — oder wieder doch."""
        if self.ed:
            self.ed.zeilennummern_einstellen(leere_verstecken=not self.an_zeilennummernLeere())

    def zeilennummernEinstellungen(self, k=None):
        """Fenster „Zeilennummer-Optionen“: alle Angaben der Zeilennummern des Abschnitts in einem Schritt."""
        if not self.ed:
            return
        d = ZeilennummernDialog(self.w, self.zeilennummernAngaben(), arten=self.ZEILENNUMMERN_FENSTERARTEN, grenzen=self.ZEILENNUMMERN_GRENZEN)
        if d.exec():
            self.ed.zeilennummern_einstellen(**d.ergebnis())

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

    def textrichtungJetzt(self) -> str:
        """Die geltende Richtung: die des markierten Textfelds, WordArts oder Formtextes, sonst die des Fließtexts im Abschnitt an der Schreibmarke."""
        if self.tt_ziel():
            r = self._wa().get("richtung") or "waagerecht"
            return "senkrecht_rl" if r == "vertikal" else r
        return self.ed.page.textrichtung if self.ed else "waagerecht"

    def textrichtungSetzen(self, k=None, art="waagerecht", ziel="abschnitt"):
        """Textrichtung wählen: Mit markiertem Textfeld, WordArt oder markierter Form dreht der Kern deren Text (wie Texttools ▸ Textrichtung),
        sonst den Fließtext — im Abschnitt an der Schreibmarke, im ganzen Dokument (``ziel`` „dokument“) oder ab hier („ab_hier“)."""
        if self.tt_ziel():
            self._wa_set(richtung=None if art == "waagerecht" else art)
        elif self.ed:
            self.ed.textrichtung_setzen(art, ziel)

    def textrichtungFenster(self, k=None):
        """Fenster „Textrichtung ändern“ wie in der Vorlage: für das markierte Textfeld, WordArt oder den Text der markierten Form, sonst für den
        Fließtext des ganzen Dokuments oder ab der Schreibmarke."""
        ziel = self.tt_ziel()
        if not ziel and not self.ed:
            return
        ziele = ((ziel, self.TEXTRICHTUNG_ZIELE[ziel]),) if ziel else self.TEXTRICHTUNG_DOKUMENTZIELE
        d = TextrichtungDialog(self.w, self.textrichtungJetzt(), reihen=self.TEXTRICHTUNG_REIHEN, namen=dict(self.TEXTRICHTUNGEN),
                               muster=self.TEXTRICHTUNG_MUSTER, ziele=ziele)
        if d.exec():
            e = d.ergebnis()
            self.textrichtungSetzen(None, e["richtung"], e["ziel"])

    def zeilenumbruch(self, k=None):
        """Zeilenumbruch ohne neuen Absatz (Umschalt+Enter)."""
        if self.ed:
            self.ed.klartext_einfuegen(" ")

    textflussumbruch = zeilenumbruch                       # „Textflussumbruch“ (Umschalt+Enter) ist bei Lunivo der Zeilenumbruch
