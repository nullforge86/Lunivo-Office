"""Klappen (Pfeilmenüs) im Reiter „Seitenlayout“ wie in der Vorlage: Ränder, Ausrichtung, Größe, Spalten, Textrichtung, Zeilennummern, Ausrichten."""
from __future__ import annotations

from PySide6.QtCore import QSize

from vcl.oberflaeche.widgets.bausteine.symbole import symbolbild
from vcl.oberflaeche.widgets.menues.vorschaubilder import format_zeichner, papier_zeichner, raender_zeichner, textrichtung_zeichner
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl, zeilenkachel
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL


class SeitenlayoutKlappen:
    """Aufklappmenüs des Reiters „Seitenlayout“."""
    @staticmethod
    def _haken_auffrischen(m, jetzt) -> None:
        """Vor dem Aufklappen die aktuelle Kachel markieren (die Menüs werden nur einmal gebaut)."""
        m.aboutToShow.connect(lambda: [k.setChecked(s == jetzt()) for s, k in m.knoepfe.items()])

    def menue_raenderKlappe(self):
        """Klappe „Seitenränder“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(320, 70))
        for art, (o, u, l, r) in self.RAND.items():
            m.kachel(art, self.RAND_NAMEN[art], zeilenkachel(raender_zeichner(o, u, l, r), self.RAND_NAMEN[art],
                                                            [f"Oben: {o} mm", f"Unten: {u} mm", f"Links: {l} mm", f"Rechts: {r} mm"], 2))
        m.trenner()
        m.fuss("Benutzerdefinierte Seitenränder …", self.w.page_setup)
        m.gewaehlt.connect(lambda art: self.w_setzeRandVorgabe(None, art))
        self._haken_auffrischen(m, self.w_randVorgabeJetzt)
        return m

    def menue_ausrichtungKlappe(self):
        """Klappe „Ausrichtung“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(170, 40))
        m.kachel("hoch", "Hochformat", zeilenkachel(format_zeichner(False), "Hochformat", bild_breite=34))
        m.kachel("quer", "Querformat", zeilenkachel(format_zeichner(True), "Querformat", bild_breite=34))
        m.gewaehlt.connect(lambda art: self.w_setzeQuer(None, art == "quer"))
        self._haken_auffrischen(m, lambda: "quer" if self.w_querJetzt() else "hoch")
        return m

    def menue_groesseKlappe(self):
        """Klappe „Größe“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(240, 48), hoehe_max=620)
        for art, (b, h) in self.PAPIER.items():
            m.kachel(art, self.PAPIER_NAMEN[art], zeilenkachel(papier_zeichner(), self.PAPIER_NAMEN[art], [f"{b} mm × {h} mm"], bild_breite=34))
        m.trenner()
        m.fuss("Weitere Papierformate …", self.w.page_setup)
        m.gewaehlt.connect(lambda art: self.w_setzePapier(None, art))
        self._haken_auffrischen(m, self.w_papierJetzt)
        return m

    def menue_spaltenKlappe(self):
        """Klappe „Spalten“."""
        m = MenueListe()
        eintraege = [m.eintrag(t, lambda n=n: self.spaltenSetzen(None, n), symbol=symbolbild(f"spalte{n}", 18), haken=False)
                     for n, t in ((1, "Eins"), (2, "Zwei"), (3, "Drei"))]
        m.eintrag("Mehr Spalten …", self.spalten, symbol=symbolbild("spalten", 18))
        m.aboutToShow.connect(lambda: [a.setChecked(i + 1 == self.w_spaltenJetzt()) for i, a in enumerate(eintraege)])
        return m

    def menue_textrichtungKlappe(self):
        """Textrichtung wie in der Vorlage. Lunivo setzt Text nur waagerecht; die senkrechten Richtungen bleiben grau."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(330, 44))
        for art, text in self.TEXTRICHTUNGEN:
            m.kachel(art, text, zeilenkachel(textrichtung_zeichner(art), text, bild_breite=40), aktiv=art == "waagerecht")
        m.trenner()
        m.fuss("Textrichtung ändern …", lambda: None).setEnabled(False)
        m.gewaehlt.connect(lambda art: self.textrichtungLinks())
        self._haken_auffrischen(m, lambda: "" if self.an_textrichtung() else "waagerecht")
        return m

    def menue_zeilennummernKlappe(self):
        """Klappe „Zeilennummern“."""
        m = MenueListe()
        keine = m.eintrag("Keine", lambda: self.zeilennummernArt(None, None), haken=False)
        fort = m.eintrag("Fortlaufend", lambda: self.zeilennummernArt(None, ""), haken=False)
        seite = m.eintrag("Jede Seite neu beginnen", lambda: self.zeilennummernArt(None, "seite"), haken=False)
        m.eintrag("Jeden Abschnitt neu beginnen", aktiv=False)
        m.trenner()
        unter = m.eintrag("Für aktuellen Absatz unterdrücken", self.zeilennummernUnterdruecken, haken=False)
        m.eintrag("Zeilennummern für leere Zeilen verstecken", aktiv=False)
        m.trenner()
        m.eintrag("Zeilennummerierungs-Einstellungen …", aktiv=False)

        def auffrischen():
            """Aktuelle Einstellung markieren."""
            pg = self.ed.page if self.ed else None
            an = bool(pg and pg.zeilennummern)
            keine.setChecked(not an); fort.setChecked(an and not pg.zeilennummern_neu); seite.setChecked(an and pg.zeilennummern_neu == "seite")
            unter.setEnabled(an); unter.setChecked(bool(self.ed) and self._ohne_zeilennr())
        m.aboutToShow.connect(auffrischen)
        return m

    def menue_ausrichtenKlappe(self):
        """Ausrichten wie in der Vorlage: die Form oder das freie Bild am Blatt ausrichten; was eine Mehrfachauswahl braucht, bleibt grau."""
        m = MenueListe()
        objekt = [m.eintrag(t, lambda w=w: self.zeichenAusrichten(None, w), symbol=symbolbild(sym, 18))
                  for w, t, sym in (("links", "Linksbündig", "kanteLinks"), ("mitte", "Zentriert ausrichten", "mitte"),
                                    ("rechts", "Rechtsbündig", "kanteRechts"), ("oben", "Oben ausrichten", "kanteOben"),
                                    ("mittig", "Mittig ausrichten", "mitte"), ("unten", "Untenbündig ausrichten", "kanteUnten"))]
        m.trenner()
        for t in ("Horizontal verteilen", "Vertikal verteilen"):
            m.eintrag(t, aktiv=False, tip="Braucht mehrere markierte Objekte.")
        m.trenner()
        for t in ("Gleiche Höhe", "Gleiche Breite", "Gleiche Größe"):
            m.eintrag(t, aktiv=False, tip="Braucht mehrere markierte Objekte.")
        m.trenner()
        m.eintrag("Relativ zur Seite", haken=True, aktiv=False, tip="Lunivo richtet am Blatt aus.")
        m.trenner()
        netz = m.eintrag("Gitternetzlinien", self.netzlinien, symbol=symbolbild("netz", 18), haken=False)
        m.eintrag("Raster …", aktiv=False)

        def auffrischen():
            """Einträge freigeben."""
            z = BL.bildlayout_ziel(self.ed) if self.ed else None
            for a in objekt:
                a.setEnabled(z is not None and z[0] == "frei")
            netz.setChecked(self.an_netzlinien())
        m.aboutToShow.connect(auffrischen)
        return m
