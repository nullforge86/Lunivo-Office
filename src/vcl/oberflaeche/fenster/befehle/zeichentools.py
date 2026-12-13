"""Befehle: Kontext-Reiter „Zeichentools“ für frei positionierte Bilder und Formen: Ausrichten, Drehen, Ebene, Umbruch, Layout, Maße.

Ein Baustein von ``KontextBefehle`` (``vcl/oberflaeche/fenster/befehle/kontextreiter/kontext.py``)."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtGui import QCursor
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_GROSS
from vcl.oberflaeche.widgets.bausteine.symbole import raster_symbol, umbruch_zeichner
from vcl.oberflaeche.fenster.befehle.hilfen import FreiMenue
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL
from vcl.oberflaeche.rendering import wordart as textfx
from vcl.oberflaeche.widgets.dialoge.formatierung import WEICH_STUFEN, ObjektFormatPanel
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe, VoreinstellungMenue


class ZeichenToolsBefehle:
    # ---- Zeichentools (Kontext-Reiter für frei positionierte Bilder und Formen) --------------------------------------------------
    """Befehle des Reiters Zeichentools."""
    def _zeichen(self):
        """(Editor, Ziel) des markierten Bildes oder (Editor, None)."""
        e = self.ed
        return (e, BL.bildlayout_ziel(e)) if e else (None, None)

    def _zeichen_edit(self):
        """Aktueller Editor."""
        return self.ed

    def menue_zeichenFormstile(self):
        """Menü der Formstile."""
        return FreiMenue.formstile(self)

    def menue_zeichenFuellung(self):
        """Menü der Füllung."""
        return FreiMenue.fuell(self)

    def menue_zeichenGliederung(self):
        """Menü der Kontur."""
        return FreiMenue.kontur(self)

    # ---- Zustand zum Ausgrauen: die Formfüllung wirkt auf ein Diagramm nicht (dessen Füllung: Diagrammtools und Seitenleiste).
    # Formstile und Gliederung bleiben frei: sie setzen und färben den Rahmen um das Diagramm.
    def kann_klappe_zeichenFuellung(self) -> bool:
        """Wahr, wenn »klappe zeichen Fuellung« derzeit möglich ist."""
        return bool(self.ed) and self.ed.objekt_art() != "diagramm"

    # ---- Texttools ▸ Text (Textfüllung, Textkontur, Texteffekte) gestaltet den Text von WordArt, Textfeld und Form; ohne Textobjekt grau.
    def kann_klappe_ttTextfuellung(self) -> bool:
        """Wahr, wenn »klappe tt Textfuellung« derzeit möglich ist."""
        return self.tt_ziel() is not None

    def kann_klappe_ttTextkontur(self) -> bool:
        """Wahr, wenn »klappe tt Textkontur« derzeit möglich ist."""
        return self.tt_ziel() is not None

    def kann_klappe_ttTexteffekte(self) -> bool:
        """Wahr, wenn »klappe tt Texteffekte« derzeit möglich ist."""
        return self.tt_ziel() is not None

    def menue_zeichenAusrichten(self):
        """Dasselbe Menü mit Bildern wie im Reiter Seitenlayout (``menue_ausrichtenKlappe``): sechs Ausrichtungen, Verteilen, Gleiche Größe, Gitternetzlinien."""
        return self.menue_ausrichtenKlappe()

    def menue_zeichenDrehen(self):
        """Menü zum Drehen."""
        m = MenueListe()
        m.eintrag("Um 90° nach rechts drehen", lambda: self.zeichenDrehen(None, 90))
        m.eintrag("Um 90° nach links drehen", lambda: self.zeichenDrehen(None, -90))
        m.eintrag("Drehung zurücksetzen", lambda: self.zeichenDrehen(None, 0))
        return m

    def menue_zeichenEbene(self):
        """Menü zur Lage vor oder hinter dem Text."""
        m = MenueListe()
        m.eintrag("Vor den Text", lambda: self.zeichenEbene(None, "vor"))
        m.eintrag("Hinter den Text", lambda: self.zeichenEbene(None, "hinter"))
        return m

    def zeichenEffekte(self, k=None):
        """Bedienaktion »zeichen Effekte«."""
        e, z = self._zeichen()
        if z is not None:
            e._frei_effekte()

    def _zeichen_effekt_setzen(self, **teile):
        """Einen Teil der Effekte (``None`` nimmt ihn weg) der gewählten freien Form setzen."""
        e, z = self._zeichen()
        if z is None or z[0] != "frei":
            self.w.lbl_msg.setText("Bitte zuerst eine Form markieren.")
            return
        fx = dict(z[2].get("fx") or {})
        for schl, v in teile.items():
            if v is None:
                fx.pop(schl, None)
            else:
                fx[schl] = dict(v)
        BL.format_setzen(e, z, fx=fx)

    def menue_zeichenEffekteKlappe(self):
        """Menü am Knopf „Formeffekte“ wie in der Vorlage: Schatten, Spiegelung, Leuchteffekt (mit Bildchen), Weiche Kanten, 3D-Drehung und
        „Weitere Effekte …“ (die Seitenleiste „Formatierung“)."""
        m = MenueListe()
        setzen = self._zeichen_effekt_setzen

        def untermenue(titel: str, keine: str) -> VoreinstellungMenue:
            """Untermenü für eine Effektart anlegen."""
            u = VoreinstellungMenue(m, keine=(keine, textfx.form_kachel_icon({}))); u.setTitle(titel); m.addMenu(u)
            return u
        sc = untermenue("Schatten", "Kein Schatten")                         # die Bildchen zeigen die Form selbst mit dem Effekt, nicht ein „A“
        sv = textfx.schatten_vorgaben()
        for abschnitt in ("Außen", "Innen", "Perspektive"):
            sc.abschnitt(abschnitt, [(str(i), textfx.form_kachel_icon({"schatten": s}), n) for i, (a, n, s) in enumerate(sv) if a == abschnitt], 3)
        sc.gewaehlt.connect(lambda k: setzen(schatten=sv[int(k)][2] if k else None))
        sp = untermenue("Spiegelung", "Keine Spiegelung")
        rv = textfx.reflektion_vorgaben()
        sp.abschnitt("Spiegelungsvarianten", [(str(i), textfx.form_kachel_icon({"reflektion": r}), n) for i, (n, r) in enumerate(rv)], 3)
        sp.gewaehlt.connect(lambda k: setzen(reflektion=rv[int(k)][1] if k else None))
        le = untermenue("Leuchteffekt", "Kein Leuchteffekt")
        lv = textfx.leuchten_vorgaben()
        le.abschnitt("Leuchtvarianten", [(str(i), textfx.form_kachel_icon({"leuchten": g}), n) for i, (n, g) in enumerate(lv)], 6)
        le.gewaehlt.connect(lambda k: setzen(leuchten=lv[int(k)][1] if k else None))
        weich = m.untermenue("Weiche Kanten")
        weich.eintrag("Keine weichen Kanten", lambda: setzen(weich=None), symbol=ObjektFormatPanel.weich_symbol(0))
        for stufe in WEICH_STUFEN:
            weich.eintrag(f"{stufe:g} Punkt".replace(".", ","), lambda s=stufe: setzen(weich={"radius": s}), symbol=ObjektFormatPanel.weich_symbol(stufe))
        dreh = m.untermenue("3D-Drehung")
        dreh.eintrag("Keine Drehung", lambda: self._zeichen_effekt_setzen(drehung=None))
        dreh.eintrag("Weitere 3D-Drehung …", self.zeichenEffekte)
        m.addSeparator()
        m.eintrag("Weitere Effekte …", self.zeichenEffekte)
        return m

    # Angaben des Textes, die „Format übertragen“ bei WordArt, Textfeld und Form zusätzlich zum Rahmen mitnimmt
    _TEXT_FORMAT = ("schrift", "pt", "fett", "kursiv", "unter", "durch", "hoch", "tief", "hervor", "fuell", "farbe", "kontur", "kontur_breite",
                    "effekt", "vorlage", "ausr", "liste", "einzug", "richtung", "zeilenabstand")

    def zeichenFormatUebertragen(self, k=None):
        """Format übertragen: der erste Druck nimmt das Format des markierten Objekts auf (Füllung, Kontur und Effekte des Rahmens; bei WordArt,
        Textfeld und Form auch Schrift, Auszeichnungen, Farben und Effekte des Textes), der zweite überträgt es auf das dann markierte Objekt."""
        e, z = self._zeichen()
        if getattr(self, "_format_pinsel", None) is None:
            text = self._wa() if self.tt_ziel() else {}
            rahmen = BL.format_merken(z)
            if rahmen is None and not text:
                self.w.lbl_msg.setText("Format übertragen: bitte zuerst ein Objekt markieren.")
                return
            self._format_pinsel = ({s: text.get(s) for s in self._TEXT_FORMAT} if text else None, rahmen)
            self.w.lbl_msg.setText("Format aufgenommen — jetzt ein anderes Objekt markieren und den Knopf noch einmal drücken.")
            return
        text, rahmen = self._format_pinsel
        self._format_pinsel = None
        ok = bool(text and self.tt_ziel() and self._wa_set(**text))
        if rahmen and e is not None and BL.format_uebertragen(e, BL.bildlayout_ziel(e), rahmen):
            ok = True
        self.w.lbl_msg.setText("Format übertragen." if ok else "Format übertragen: bitte zuerst das Zielobjekt markieren.")

    def an_zeichenFormatUebertragen(self):
        """Schaltzustand von »zeichen Format Uebertragen«: Wahr, solange ein aufgenommenes Format auf das Ziel wartet."""
        return getattr(self, "_format_pinsel", None) is not None

    def zeichenAusrichten(self, k=None, wie="links"):
        """Bedienaktion »zeichen Ausrichten«: ein Objekt am Blatt, mehrere gewählte Objekte nach dem Bezug des Ausrichten-Menüs."""
        if self.ed and len(self.ed.objekte_gewaehlt()) > 1:
            return self.ed.objekte_anordnen(wie)
        e, z = self._zeichen()
        BL.ausrichten(e, z, wie)

    def zeichenDrehen(self, k=None, grad=90):
        """Bedienaktion »zeichen Drehen«: um ``grad`` weiterdrehen (derselbe Befehl wie Kontextmenü ▸ Drehen, ``objekt_drehen``), 0 setzt zurück."""
        e, z = self._zeichen()
        if z is not None and z[0] == "text":                          # Bild im Text: dieselbe Angabe ``dreh`` wie ein freies Bild
            z = BL.bild_ziel(e)
            if z is not None:
                BL.frei_aendern(e, z, dreh=0.0 if grad == 0 else (float(z[2].get("dreh", 0.0)) + float(grad)) % 360)
        elif z is not None and z[0] == "frei":
            BL.frei_aendern(e, z, dreh=0.0) if grad == 0 else e.objekt_drehen(float(grad))

    def zeichenEbene(self, k=None, wo="vor"):
        """Bedienaktion »zeichen Ebene«."""
        e, z = self._zeichen()
        BL.ebene(e, z, wo == "vor")

    def zeichenVorn(self, k=None):
        """Bedienaktion »zeichen Vorn«."""
        self.zeichenEbene(None, "vor")

    def zeichenHinten(self, k=None):
        """Bedienaktion »zeichen Hinten«."""
        self.zeichenEbene(None, "hinter")

    def zeichenStapel(self, k=None, wohin="vor"):
        """Stapelreihenfolge des gewählten freien Objekts unter den anderen Objekten: ``vor``/``zurueck`` eine Ebene, ``vorn``/``hinten`` ganz nach
        vorn bzw. hinten (derselbe Befehl wie Kontextmenü ▸ Anordnen und der Auswahlbereich)."""
        return bool(self.ed) and self.ed.objekt_ebene(str(wohin))

    # Textumbruch Stil wie in der Vorlage: Liste mit Bildchen (Schlüssel des Popups ``LayoutOptionenObjekt``, Beschriftung der Vorlage)
    UMBRUCH_MENUE = (("textfluss", "Mit Text in Zeile"), ("quadrat", "Quadrat"), ("passend", "Eng"), ("hinter", "Hinter den Text"),
                     ("vor", "Vor den Text"), ("obenunten", "Oben und unten"), ("transparent", "Durch"))

    def _zeichen_umbruch_setzen(self, art: str):
        """Textumbruch des Objekts setzen."""
        e, z = self._zeichen()
        if z is not None:
            BL.anwenden(e, z, {"umbruch": art})

    def menue_zeichenUmbruchKlappe(self):
        """Menü des Textumbruchs."""
        m = MenueListe()
        for art, text in self.UMBRUCH_MENUE:
            m.eintrag(text, lambda a=art: self._zeichen_umbruch_setzen(a), symbol=raster_symbol(umbruch_zeichner(art), QSize(ICON_GROSS, ICON_GROSS)))
        m.trenner()
        m.eintrag("Weitere Layoutoptionen …", self.zeichenLayout)
        return m

    def zeichenUmbruch(self, k=None):
        """Bedienaktion »zeichen Umbruch«."""
        e, z = self._zeichen()
        if z is not None:
            e._frei_layout_popup(QCursor.pos())

    def zeichenLayout(self, k=None):
        """Bedienaktion »zeichen Layout«."""
        e, z = self._zeichen()
        if z is not None:
            e.bild_layout_dialog()

    def zeichenMasse(self, breite_mm=None, hoehe_mm=None):
        """Breite und Höhe des Objekts setzen."""
        e, z = self._zeichen()
        BL.masse_setzen(e, z, breite_mm, hoehe_mm)
