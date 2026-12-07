"""Zeichenformat im Band „Start“: die Befehle, die ein Fenster oder die Seitenleiste öffnen (Texteffekte, Schreibweise, Zeichenskalierung, umschlossene Zeichen, Leitzeichen, Schriftart)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.dialoge.formatierung import (
    RubyDialog, SchreibweiseDialog, SchriftartDialog, TexteffektDialog, UmschlosseneZeichenDialog, aus_zeichen, zu_zeichen,
)
from writer.anbindung import umschlossen_text
from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from writer.anbindung import schrift as schrift_von
from vcl.oberflaeche.rendering import wordart as texteffekt


class TextZeichenDialoge:
    """Befehle, die Dialoge zur Zeichenformatierung öffnen."""
    def texteffekte(self, k=None):
        """„Texteffekte formatieren“ in der rechten Seitenleiste: die Änderungen wirken sofort an der Markierung, solange der Bereich offen ist."""
        if not self.ed:
            return
        self.w.texteffekte_seitenleiste()

    def _effekt_setzen(self, **teile) -> None:
        """Einen Teil der Texteffekte der Markierung ersetzen (Wert ``None`` nimmt ihn weg); die übrigen Effekte bleiben."""
        if not self.ed:
            return
        w = texteffekt.aus_zeichen(self._zeichen_dict())
        for k, v in teile.items():
            if v is None:
                w.pop(k, None)
            else:
                w[k] = v
        self.ed._zf(texteffekt.zu_zeichen(w))

    def texteffekteFenster(self, k=None):
        """Dasselbe als eigenes Fenster (mit „OK“), wie es das Schriftart-Fenster und die Formatvorlage benutzen."""
        if not self.ed:
            return
        d = TexteffektDialog(self.w, texteffekt.aus_zeichen(self._zeichen_dict()))
        if d.exec():
            self.ed._zf(texteffekt.zu_zeichen(d.werte()))

    def effekt(self, k=None):
        """Bedienaktion »effekt«."""
        if not self.ed:
            return
        m = MenueListe()
        m.eintrag("Kapitälchen", lambda: self.ed.grossschreibung_setzen("kapitaelchen"))
        m.eintrag("Großbuchstaben (Anzeige)", lambda: self.ed.grossschreibung_setzen("gross"))
        m.eintrag("Normal", lambda: self.ed.grossschreibung_setzen("normal"))
        m.addSeparator()
        m.eintrag("Texteffekte …", self.texteffekte)
        m.addSeparator()
        for t, px in (("Zeichenabstand: eng", -1.0), ("Zeichenabstand: normal", 0.0), ("Zeichenabstand: weit", 2.0),
                      ("Zeichenabstand: sehr weit", 4.0)):
            m.eintrag(t, lambda px=px: self.ed.zeichenabstand_setzen(px))
        self._popup(m)

    def schreibweiseFenster(self, k=None):
        """Das Fenster „Groß-/Kleinschreibung“ (Zusatzfenster in der Seitenleiste)."""
        if not self.ed:
            return
        d = SchreibweiseDialog(self.w, getattr(self, "_schreibweise", "satz"))
        if ausfuehren(d):
            self._schreibweise = d.art()
            self.ed.schreibweise_aendern(self._schreibweise)

    def zeichenSkalierung(self, k=None, prozent=100):
        """Zeichenskalierung: Breite der Zeichen des gewählten Texts in Prozent (wie „Skalieren“ im Fenster Schriftart)."""
        if self.ed:
            self.ed._zf({"skalierung": float(prozent) if int(prozent) not in (0, 100) else None})

    def umschlosseneZeichen(self, k=None):
        """Das Fenster „Eingeschlossene Zeichen“: der gewählte Text bekommt Kreis, Quadrat, Dreieck oder Raute."""
        if not self.ed:
            return
        d = UmschlosseneZeichenDialog(self.w, self.ed.auswahl_text().replace("\u2029", " "))
        if not ausfuehren(d):
            return
        w = d.werte()
        if not w["text"]:
            return
        zeichen = {"umschlossen": umschlossen_text(w["form"], w["vorlage"])}
        self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_text_einfuegen(self.ed.kennung, w["text"], format=zeichen))                # ersetzt die Auswahl, ein Schritt

    def phonetischesLeitzeichen(self, k=None):
        """Das Fenster „Phonetisches Leitzeichen“: Leittext über dem gewählten Text."""
        if not self.ed:
            return
        text = self.ed.auswahl_text().replace("\u2029", " ")
        if not text:
            self.w.statusBar().showMessage("Phonetisches Leitzeichen: erst den Text markieren.", 4000)
            return
        d = RubyDialog(self.w, [(ch, "") for ch in text], schrift_von(self._zeichen_dict()).family)
        if not ausfuehren(d):
            return
        teile = d.zeilen()

        self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_leittext_setzen(self.ed.kennung, teile))

    # ---- Fenster „Schriftart“ ---------------------------------------------------------------------------
    def schriftartMehr(self, k=None):
        """Bedienaktion »schriftart Mehr«."""
        if not self.ed:
            return
        """Fenster „Schriftart“ (Baukasten): Schrift, Schnitt, Größe, Farbe, Unterstreichung, Effekte, Zeichenabstand."""
        w = aus_zeichen(self._zeichen_dict(), *self.ed.standardschrift())
        w["versteckt"] = self.ed.ist_versteckt()
        d = SchriftartDialog(self.w, w)
        if ausfuehren(d):
            neu = d.werte()
            if neu.pop("als_standard", False):                  # „Standard …“: Schrift und Größe für neue Dokumente merken
                if neu["schrift"]:
                    self.w.settings.set("standard/schrift", neu["schrift"])
                if neu["groesse"]:
                    self.w.settings.set("standard/groesse", neu["groesse"])
                self.w.statusBar().showMessage("Die Schrift gilt jetzt als Standard für neue Dokumente.", 5000)
            self.ed._zf(zu_zeichen(neu))
            if "effekt" in neu:
                self.ed._zf(texteffekt.zu_zeichen(neu["effekt"]))
            if neu["versteckt"] != w["versteckt"]:
                self.ed.versteckt_setzen(neu["versteckt"])
