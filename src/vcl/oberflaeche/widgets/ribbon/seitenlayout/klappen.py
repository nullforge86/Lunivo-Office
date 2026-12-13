"""Klappen (Pfeilmenüs) im Reiter „Seitenlayout“ wie in der Vorlage: Ränder, Ausrichtung, Größe, Spalten, Textrichtung, Zeilennummern, Ausrichten."""
from __future__ import annotations

from PySide6.QtCore import QSize

from vcl.oberflaeche.widgets.bausteine.abstaende import (BREITE_SEITENKLAPPE_BILD, BREITE_SEITENKLAPPE_GROESSE, BREITE_SEITENKLAPPE_RAENDER,
                                                        BREITE_SEITENKLAPPE_SCHMAL, BREITE_SEITENKLAPPE_TEXTRICHTUNG, HOEHE_SEITENKLAPPE_ZEILE)
from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from vcl.oberflaeche.widgets.menues.vorschaubilder import (ausrichtung_zeichner, papier_zeichner, raender_zeichner, spalten_zeichner,
                                                           textrichtung_blatt_zeichner)
from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, menue_aus_daten
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl, zeilenkachel
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL


class SeitenlayoutKlappen:
    """Aufklappmenüs des Reiters „Seitenlayout“."""
    @staticmethod
    def _haken_auffrischen(m, jetzt) -> None:
        """Vor dem Aufklappen die aktuelle Kachel markieren (die Menüs werden nur einmal gebaut)."""
        m.aboutToShow.connect(lambda: [k.setChecked(s == jetzt()) for s, k in m.knoepfe.items()])

    @staticmethod
    def _seitenkachel(bild, titel: str, angaben=(), angaben_spalten: int = 1):
        """Zeile der Klappen „Ränder“, „Ausrichtung“, „Größe“, „Spalten“ und „Textrichtung“: links das Blattbild, überall im selben Feld."""
        return zeilenkachel(bild, titel, list(angaben), angaben_spalten, BREITE_SEITENKLAPPE_BILD)

    def menue_raenderKlappe(self):
        """Klappe „Seitenränder“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(BREITE_SEITENKLAPPE_RAENDER, HOEHE_SEITENKLAPPE_ZEILE))
        for art, (o, u, l, r) in self.RAND.items():
            m.kachel(art, self.RAND_NAMEN[art], self._seitenkachel(raender_zeichner(self.PAPIER["a4"], (o, u, l, r)), self.RAND_NAMEN[art],
                                                                   [f"Oben: {o} mm", f"Unten: {u} mm", f"Links: {l} mm", f"Rechts: {r} mm"], 2))
        m.trenner()
        m.fuss("Benutzerdefinierte Seitenränder …", self.w.page_setup)
        m.gewaehlt.connect(lambda art: self.w_setzeRandVorgabe(None, art))
        self._haken_auffrischen(m, self.w_randVorgabeJetzt)
        return m

    def menue_ausrichtungKlappe(self):
        """Klappe „Ausrichtung“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(BREITE_SEITENKLAPPE_SCHMAL, HOEHE_SEITENKLAPPE_ZEILE))
        (b, h), rand = self.PAPIER["a4"], self.RAND["normal"]
        m.kachel("hoch", "Hochformat", self._seitenkachel(ausrichtung_zeichner((b, h), rand), "Hochformat"))
        m.kachel("quer", "Querformat", self._seitenkachel(ausrichtung_zeichner((h, b), rand), "Querformat"))
        m.gewaehlt.connect(lambda art: self.w_setzeQuer(None, art == "quer"))
        self._haken_auffrischen(m, lambda: "quer" if self.w_querJetzt() else "hoch")
        return m

    def menue_groesseKlappe(self):
        """Klappe „Größe“."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(BREITE_SEITENKLAPPE_GROESSE, HOEHE_SEITENKLAPPE_ZEILE), hoehe_max=620)
        laengste = max(max(masse) for masse in self.PAPIER.values())          # alle Formate im selben Maßstab: das größte füllt das Bildfeld
        for art, (b, h) in self.PAPIER.items():
            bild = papier_zeichner((b, h), self.RAND["normal"], laengste, art in self.UMSCHLAEGE)
            m.kachel(art, self.PAPIER_NAMEN[art], self._seitenkachel(bild, self.PAPIER_NAMEN[art], [f"{b} mm × {h} mm"]))
        m.trenner()
        m.fuss("Weitere Papierformate …", self.w.page_setup)
        m.gewaehlt.connect(lambda art: self.w_setzePapier(None, art))
        self._haken_auffrischen(m, self.w_papierJetzt)
        return m

    def menue_spaltenKlappe(self):
        """Klappe „Spalten“: das Blatt mit dem Text in so vielen Spalten."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(BREITE_SEITENKLAPPE_SCHMAL, HOEHE_SEITENKLAPPE_ZEILE))
        for n, t in ((1, "Eins"), (2, "Zwei"), (3, "Drei")):
            m.kachel(str(n), t, self._seitenkachel(spalten_zeichner(self.PAPIER["a4"], self.RAND["normal"], n), t))
        m.trenner()
        m.fuss("Mehr Spalten …", self.spalten)
        m.gewaehlt.connect(lambda art: self.spaltenSetzen(None, int(art)))
        self._haken_auffrischen(m, lambda: str(self.w_spaltenJetzt()))
        return m

    def menue_textrichtungKlappe(self):
        """Textrichtung wie in der Vorlage. Mit markiertem Textfeld, WordArt oder markierter Form gelten die sechs Richtungen für deren Text (der Kern
        dreht ihn wie in den Texttools), sonst für den Fließtext des Abschnitts an der Schreibmarke; „Textrichtung ändern …“ wählt dort zwischen dem
        ganzen Dokument und dem Dokument ab hier."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(BREITE_SEITENKLAPPE_TEXTRICHTUNG, HOEHE_SEITENKLAPPE_ZEILE))
        for art, text in self.TEXTRICHTUNGEN:
            m.kachel(art, text, self._seitenkachel(textrichtung_blatt_zeichner(art, self.PAPIER["a4"], self.RAND["normal"]), text))
        m.trenner()
        m.fuss("Textrichtung ändern …", self.textrichtungFenster)
        m.gewaehlt.connect(lambda art: self.textrichtungSetzen(None, art))
        self._haken_auffrischen(m, self.textrichtungJetzt)
        return m

    def menue_umbruecheLayoutKlappe(self):
        """Umbrüche im Seitenlayout: dieselben Befehle wie unter Einfügen, beschriftet wie in der Seitenlayout-Vorlage."""
        return self.umbrueche_menue(self.UMBRUECHE_TEXTE)

    def menue_zeilennummernKlappe(self):
        """Klappe „Zeilennummern“ wie in der Vorlage: keine oder der Neubeginn, dann die Schalter für den Absatz und für leere Zeilen, unten das
        Fenster „Zeilennummer-Optionen“. Alles gilt für den Abschnitt an der Schreibmarke."""
        m = MenueListe()
        arten = {None: m.eintrag("Keine", lambda: self.zeilennummernArt(None, None), haken=False)}
        for art, text in self.ZEILENNUMMERN_ARTEN:
            arten[art] = m.eintrag(text, lambda a=art: self.zeilennummernArt(None, a), haken=False)
        m.trenner()
        unter = m.eintrag("Für aktuellen Absatz unterdrücken", self.zeilennummernUnterdruecken, haken=False)
        leere = m.eintrag("Zeilennummern für leere Zeilen verstecken", self.zeilennummernLeereVerstecken, haken=False)
        m.trenner()
        m.eintrag("Zeilennummerierungs-Einstellungen …", self.zeilennummernEinstellungen)

        def auffrischen():
            """Aktuelle Einstellung markieren."""
            jetzt = self.zeilennummernJetzt()
            for art, eintrag in arten.items():
                eintrag.setChecked(art == jetzt)
            unter.setChecked(bool(self.ed) and self._ohne_zeilennr())
            leere.setChecked(self.an_zeilennummernLeere())
        m.aboutToShow.connect(auffrischen)
        return m

    def menue_ausrichtenKlappe(self):
        """Ausrichten wie in der Vorlage: oben der Bezug (Untermenü), die sechs Ausrichtungen am Blatt, Verteilen, Gleiche Größe, Gitternetzlinien und
        Raster. Die Zeilen stehen in ``daten/ausrichten.json``; das Menü wird bei jedem Öffnen neu gebaut, damit Grau und Haken stimmen.
        Mehrere Objekte (Umschalt- oder Strg-Klick) richten sich nach dem gewählten Bezug, ein einzelnes am Blatt; Verteilen und Angleichen brauchen
        mehrere."""
        m = MenueListe()

        def frei() -> bool:
            """Wahr, wenn ein frei liegendes Objekt markiert ist."""
            z = BL.bildlayout_ziel(self.ed) if self.ed else None
            return z is not None and z[0] == "frei"

        def mehrere() -> bool:
            """Wahr, wenn mehrere freie Objekte markiert sind."""
            return bool(self.ed) and len(self.ed.objekte_gewaehlt()) > 1
        aktionen = {w: (lambda w=w: self.zeichenAusrichten(None, w)) for w in BL.AUSRICHTEN}
        aktionen.update({w: (lambda w=w: self.ed.objekte_anordnen(w)) for w in ("h_verteilen", "v_verteilen", "gleiche_hoehe", "gleiche_breite",
                                                                                 "gleiche_groesse")})
        aktionen["bezug"] = lambda wert: setattr(self.ed.ansicht, "ausrichten_bezug", wert)
        aktionen["netz"] = lambda _an: self.netzlinien()
        zustaende = {"frei": frei, "mehrere": mehrere, "bezug": lambda: self.ed.ansicht.ausrichten_bezug if mehrere() else "seite",
                     "raster": lambda: False, "netz": self.an_netzlinien}
        anschluss = MenueAnschluss(aktionen, zustaende)

        def fuellen() -> None:
            """Zeilen aus den Daten bauen (alte Untermenüs weg)."""
            for a in m.actions():
                if a.menu() is not None:
                    a.menu().deleteLater()
            m.clear()
            menue_aus_daten(m, lade("ausrichten")["menue"], anschluss)
        fuellen()
        m.aboutToShow.connect(fuellen)
        return m
