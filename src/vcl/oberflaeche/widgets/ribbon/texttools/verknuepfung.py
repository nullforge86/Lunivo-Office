"""Texttools ▸ Format übertragen, Textfelder verknüpfen (der Text läuft von A nach B), Einstellungen und „Text bearbeiten“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.funktionen.objekte import ist_verknuepft, objekt_textfelder, textfeld_hat_nachfolger
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import verknuepfen, loesen


class TextToolsVerknuepfung:
    """Befehle „Verknuepfung“ des Reiters „Textwerkzeuge“."""
    def ttFormatUebertragen(self, k=None):
        """Format des markierten WordArt/Textfelds (Schrift, Auszeichnungen, Farben, Effekte, Form) aufnehmen; beim nächsten markierten Objekt
        denselben Knopf noch einmal drücken, dann wird es übertragen."""
        d = self._wa()
        schluessel = ("schrift", "pt", "fett", "kursiv", "unter", "durch", "hoch", "tief", "hervor", "fuell", "farbe", "kontur", "kontur_breite",
                      "effekt", "vorlage", "ausr", "liste", "einzug", "richtung", "zeilenabstand")
        if getattr(self, "_tt_pinsel", None) is None:
            if not d:
                self.w.lbl_msg.setText("Bitte zuerst ein WordArt oder Textfeld markieren.")
                return
            self._tt_pinsel = ({s: d.get(s) for s in schluessel}, BL.format_merken(BL.bildlayout_ziel(self.ed)))
            self.w.lbl_msg.setText("Format aufgenommen — jetzt ein anderes WordArt oder Textfeld markieren und den Knopf noch einmal drücken.")
            return
        text, form = self._tt_pinsel
        self._tt_pinsel = None
        if self._wa_set(**text):
            if form:
                BL.format_uebertragen(self.ed, BL.bildlayout_ziel(self.ed), form)
            self.w.lbl_msg.setText("Format übertragen.")

    # ---- Verknüpfung erstellen: Textfelder verketten (Text läuft von A nach B), wie in der Vorlage ---------------------------------------------
    def _tt_felder(self):
        """Die Textfelder, mit denen das markierte verknüpft werden kann (Schlüssel, Anzeigename): nicht es selbst, keins mit Vorgänger."""
        e = self.ed
        jetzt = getattr(e, "_frei_sel", None)
        out = []
        for key, a in objekt_textfelder(e.kennung):
            d = a.get("daten") or {}
            if key != jetzt and not d.get("von"):
                t = str(d.get("gezeigt", d.get("text", ""))).strip().replace("\n", " ")
                out.append((key, f"Textfeld: {t[:24] or '(leer)'}"))
        return out

    def menue_ttVerknuepfung(self):
        """Das markierte Textfeld mit einem anderen verknüpfen (der Text läuft weiter) oder die Verknüpfung lösen."""
        m = MenueListe()

        def fuellen():
            """Menü der Textfeldverknüpfung füllen."""
            m.clear()
            ist = self.tt_art() == "textfeld"
            felder = self._tt_felder() if ist and not (ist_verknuepft(self.ed.kennung, self.ed._frei_sel) and
                                                        textfeld_hat_nachfolger(self.ed.kennung, self.ed._frei_sel)) else []
            for key, name in felder:
                m.eintrag("Verknüpfen mit " + name, lambda k=key: self.ttVerknuepfen(None, k))
            if not felder:
                m.eintrag("Kein Textfeld zum Verknüpfen", None, aktiv=False)
            m.trenner()
            m.eintrag("Verknüpfung aufheben", self.ttVerknuepfungLoesen, aktiv=ist and ist_verknuepft(self.ed.kennung, self.ed._frei_sel))
        m.aboutToShow.connect(fuellen)
        fuellen()
        return m

    def ttVerknuepfen(self, k=None, ziel=None):
        """Das markierte Textfeld mit ``ziel`` verknüpfen: was nicht mehr hineinpasst, läuft dort weiter."""
        if self.tt_art() != "textfeld" or ziel is None or not verknuepfen(self.ed, self.ed._frei_sel, ziel):
            self.w.lbl_msg.setText("Verknüpfen geht nur von einem markierten Textfeld zu einem freien Textfeld ohne Vorgänger.")
            return
        self.w._sync_format()

    def ttVerknuepfungLoesen(self, k=None):
        """Bedienaktion »tt Verknuepfung Loesen«."""
        if self.tt_art() != "textfeld" or not loesen(self.ed, self.ed._frei_sel):
            self.w.lbl_msg.setText("Bitte zuerst ein verknüpftes Textfeld markieren.")
            return
        self.w._sync_format()

    def menue_ttEinstellungen(self):
        """Einstellungen wie in der Vorlage: die Fenster zum markierten Objekt (Seitenleiste „Formatierung“, Layout, Text)."""
        m = MenueListe()
        m.eintrag("Formatierung: Füllung und Linie …", lambda: self.ed and self.ed._frei_linien_fenster())
        m.eintrag("Formatierung: Effekte …", self.ttFormEffekte)
        m.eintrag("Layout …", lambda: self.ed and self.ed.bild_layout_dialog())
        m.eintrag("Text bearbeiten …", self.ttTextBearbeiten)
        return m

    def ttTextBearbeiten(self, k=None):
        """Bedienaktion »tt Text Bearbeiten«."""
        art = self.tt_ziel()
        if art in ("textfeld", "form"):
            self.textfeldBearbeiten()
        elif art == "wordart":
            self.wordartBearbeiten()
        else:
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt oder Textfeld markieren.")
