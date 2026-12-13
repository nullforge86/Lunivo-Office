"""Einfügen ▸ Schnellbausteine: AutoText-Liste, AutoText hinzufügen, das Fenster „Felder“ und die Textbausteine."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.anbindung import hinzufuegen, laden, standard_aus_bausteine, einfuegen, toc_vorgabe
from vcl.oberflaeche.rendering import textfelder as F
from vcl.oberflaeche.widgets.dialoge.einfuegen import AutoTextDialog, FelderDialog
import writer.referenzwerkzeuge.steuerung as RW


class EinfuegenBausteine:
    """Befehle „Bausteine“ des Reiters „Einfügen“."""
    def menue_schnellbausteineKlappe(self):
        """Schnellbausteine wie in der Vorlage: Datum und Uhrzeit …, Formulare ▸, AutoText-Liste ▸ und Felder …; darunter die Textbausteine:
        Schnellbaustein einfügen (F3) und Textbausteine verwalten …"""
        m = MenueListe()
        m.eintrag("Datum und Uhrzeit …", self.datumUhrzeit, symbol=self._sym("datumuhrzeit"))
        formulare = m.untermenue("Formulare", self._sym("formfeld"))
        formulare.eintrag("Text-Formularfeld", self.formTextfeld)
        formulare.eintrag("Kontrollkästchen-Formularfeld", self.formKasten)
        formulare.eintrag("Dropdown-Formularfeld", self.formAuswahl)
        formulare.eintrag("Datumsfeld", self.formDatum)
        formulare.eintrag("Schaltfläche", self.formKnopf)
        formulare.eintrag("Formularfeld-Optionen …", self.formOptionen, aktiv=bool(self.ed and F.feld_bei_marke(self.ed)))
        formulare.trenner()
        formulare.eintrag("Formularfeld-Schattierung", self.formSchattierung, symbol=self._sym("formfeld"),
                          haken=bool(self.ed and F.schattierung_an(self.ed)))
        formulare.eintrag("Formularfeld zurücksetzen", self.formLeeren)
        formulare.eintrag("Formular schützen", self.formSchuetzen)
        liste = m.untermenue("AutoText-Liste", self._sym("baustein"))
        liste.aboutToShow.connect(lambda: (liste.clear(), self._bausteine_fuellen(liste)))
        m.eintrag("Felder …", self.felder, symbol=self._sym("feld"))
        m.addSeparator()
        m.eintrag("Schnellbaustein einfügen", self.schnellbaustein, symbol=self._sym("baustein"), kuerzel="F3")
        m.eintrag("Textbausteine verwalten …", self.textbaustein)
        return m

    def _bausteine_fuellen(self, m) -> None:
        """AutoText-Liste wie in der Vorlage: die vier Seitenzahl-Texte, dann die eigenen und mitgelieferten Bausteine, zuletzt
        „AutoText hinzufügen …“ (nur mit Markierung); „Textbausteine verwalten …“ steht im Menü darüber."""
        for name, teile in self.AUTOTEXTE_SEITE:
            m.eintrag(name, lambda teile=teile: self._autotext_seite(teile))
        for titel, liste in (("Eigene", laden()), ("Standard", standard_aus_bausteine())):
            if not liste:
                continue
            m.addSection(titel)
            for b in liste:
                m.eintrag(b.name + (f"   [{b.kuerzel}]" if b.kuerzel else ""),
                            lambda b=b: self.ed and self.ed.ansicht._befehl(lambda: einfuegen(self.ed.kennung, b)))
        m.addSeparator()
        m.eintrag("AutoText hinzufügen …", self.autotextHinzufuegen, symbol=self._sym("baustein"),
                  aktiv=bool(self.ed and self.ed.hat_auswahl()))

    def _autotext_seite(self, teile) -> None:
        """AutoText einfügen."""
        if not self.ed:
            return
        kontext = F.kontext_sammeln(self.ed)
        for t in teile:
            if isinstance(t, tuple):
                F.feld_einfuegen(self.ed, t[0], F.ergebnis(t[0], kontext))
            else:
                self.ed.text_einfuegen(t)
        self.ed.geaendert_setzen(True)

    def autotextHinzufuegen(self, k=None):
        """Die Markierung als AutoText (Textbaustein) speichern; der Name kommt aus dem Fenster „AutoText erstellen“."""
        if not self.ed or not self.ed.hat_auswahl():
            return
        d = AutoTextDialog(self.w, self.ed.auswahl_text().replace("\u2029", " "))
        if d.exec() and d.name():
            hinzufuegen(self.ed.kennung, d.name())
            self.w.statusBar().showMessage(f"AutoText „{d.name()}“ gespeichert.", 4000)

    def schnellbausteine(self, k=None):
        """Bedienaktion »schnellbausteine«."""
        self._popup(self.menue_schnellbausteineKlappe())

    def felder(self, k=None):
        """Fenster „Felder“ (Schnellbausteine ▸ Felder …). TOC fügt ein echtes Inhaltsverzeichnis ein, TC einen ausgeblendeten
        Eintrag; alle anderen Felder stehen mit Ergebnis und Feldanweisung im Text."""
        if not self.ed:
            return
        import re
        t = self.w.current_tab()
        kontext = F.kontext_sammeln(self.ed, self.w.settings.get("benutzer/name", ""), getattr(t, "path", "") or "")
        d = FelderDialog(self.w, kontext)
        if not d.exec():
            return
        anweisung, text = d.feld()
        if anweisung.upper().startswith("TOC"):
            m = re.search(r'\\o\s*"(\d)-(\d)"', anweisung)
            RW.verweise_befehle(self.ed.kennung).verzeichnis_einfuegen("toc", dict(toc_vorgabe(), ebenen=int(m.group(2)) if m else 3))
            return
        F.feld_einfuegen(self.ed, anweisung, text, versteckt=anweisung.upper().startswith("TC"))
