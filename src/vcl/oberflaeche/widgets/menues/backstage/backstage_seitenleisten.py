"""Steuerung der linken und rechten Backstage-Seitenleisten."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK as _A_BLOCK, ABSTAND_GROSS as _A_GROSS, ABSTAND_MITTEL as _A_MITTEL

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QFrame

from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen

from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import NAVIGATION
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import TITEL
from vcl.oberflaeche.widgets.seitenleisten.andocken import Andockung
from writer.funktionen.seitenbereiche import bereichskatalog
import vcl.oberflaeche.widgets.bausteine.symbole as icons
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_SCHIENE_FAKTOR, SCHRIFT_SCHIENE_MIN_PT
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, BREITE_SCHIENE, BREITE_SCHIENE_BESCHRIFTET, GROESSE_KNOPF_SCHIENE, GROESSE_KNOPF_SCHIENE_TEXT, ICON_ASSISTENT, ICON_KNOPF_GROSS, ICON_LISTE, ICON_MITTEL, RAND_SCHIENE


class BackstageSeitenleistenBaustein:
    """Baustein für die linken und rechten Backstage-Seitenleisten."""

    NAVIGATION_LINKS = "navigation"                                              # der eine Knopf für Überschriften, Abschnitte und Lesezeichen

    def _leiste_links(self):
        """Schmale Leiste links, gegliedert wie die rechte: Suchen und Navigation (Überschriften, Abschnitte, Lesezeichen — oben im Feld als Reiter),
        dann Kommentare, Änderungen und Noten, dann Vorlesen. Ein Klick öffnet das Feld, ein zweiter schließt es. Ganz unten steht, solange links ein
        Fenster offen ist (zum Beispiel „Stimme und Tempo“), sein eigener Knopf."""
        leiste = rahmen("flach", name="leisteLinks")
        leiste.setFixedWidth(BREITE_SCHIENE)
        v = _spalte("panel", leiste)
        self._links = {}
        for key, sym, tip in (("suche", "lupe", TITEL["suche"]),
                              (self.NAVIGATION_LINKS, "gliederung", "Navigation — " + ", ".join(TITEL[k] for k in NAVIGATION)),
                              ("kommentare", "notiz", TITEL["kommentare"]), ("aenderungen", "verfolgt", TITEL["aenderungen"]), ("noten", "fussnote", TITEL["noten"]),
                              ("vorlesen", "vorlesen", TITEL["vorlesen"]), (self.UNTERFUNKTION, "sliders-horizontal", "Unterfunktion")):
            b = werkzeugknopf("fest", symbol=sym, symbolgroesse="mittel", symbol_merken=True, symbol_einpassen=True, tooltip=tip, name=tip.split(" — ")[0],
                              umschaltbar=True, groesse=GROESSE_KNOPF_SCHIENE, flach=False, aktion=lambda k=key: self._links_klick(k))
            if key in ("kommentare", "vorlesen", self.UNTERFUNKTION):
                v.addSpacing(_A_MITTEL)
            v.addWidget(b)
            self._links[key] = b
        v.addStretch(1)
        self.navigation.zustandGeaendert.connect(self._links_sync)
        self._links_sync()
        return leiste


    KURZTEXT_LINKS = {"suche": "Suchen", "navigation": "Navigation", "kommentare": "Kommentare", "aenderungen": "Änderungen", "noten": "Noten", "vorlesen": "Vorlesen"}

    def leisten_beschriften(self) -> None:
        """Option „Seitenleisten mit Text“: unter jedem Symbol der beiden Randleisten steht sein Name (breitere Leiste, kleinere Schrift)."""
        mit = self.settings.get_bool("ui/leisten_text", False)
        for leiste_name, knoepfe, kurz in (("leisteLinks", getattr(self, "_links", {}), self.KURZTEXT_LINKS),
                                           ("leisteRechts", getattr(self, "_rechts", {}), {})):
            leiste = self.findChild(QFrame, leiste_name)
            if leiste is None:
                continue
            leiste.setFixedWidth(BREITE_SCHIENE_BESCHRIFTET if mit else BREITE_SCHIENE)
            for key, b in knoepfe.items():
                if mit:
                    b.setText(kurz.get(key, key)); b.setToolTipDuration(-1)
                    f = b.font(); f.setPointSizeF(max(SCHRIFT_SCHIENE_MIN_PT, f.pointSizeF() * SCHRIFT_SCHIENE_FAKTOR)); b.setFont(f)
                    b.setToolButtonStyle(Qt.ToolButtonTextUnderIcon); b.setFixedSize(*GROESSE_KNOPF_SCHIENE_TEXT)
                else:
                    name = kurz.get(key, key)
                    b.setText(""); b.setFont(self.font())
                    b.setAccessibleName(name)                                    # ohne Text unter dem Symbol: der Name bleibt als Tooltip und für die Bedienhilfe
                    if not b.toolTip():
                        b.setToolTip(name)
                    b.setToolButtonStyle(Qt.ToolButtonIconOnly); b.setFixedSize(*GROESSE_KNOPF_SCHIENE)

    def _links_felder(self, key: str) -> tuple:
        """Die Felder hinter einem Knopf der linken Leiste: „Navigation“ steht für drei, jeder andere für sein eigenes."""
        return NAVIGATION if key == self.NAVIGATION_LINKS else (key,)

    def _links_klick(self, key: str):
        """Linke Seitenleiste umschalten. „Navigation“ öffnet das zuletzt gezeigte ihrer drei Felder; der Knopf eines offenen Fensters kehrt zu ihm zurück
        und schließt es, wenn es schon vorn steht — wie rechts."""
        nav = self.navigation
        if key == self.UNTERFUNKTION:
            if nav.unterfunktion_sichtbar():
                nav.unterfunktion_schliessen()
            else:
                nav.show()
                nav.unterfunktion_zeigen()
        elif nav.isVisible() and nav.aktuelle_seite in self._links_felder(key):
            nav.hide()
        else:
            nav.show()
            if key == "suche":
                nav.suche_zeigen()
            else:
                nav.zeige_tab(nav.zuletzt_navigation if key == self.NAVIGATION_LINKS else key)
        self._links_sync()


    def _links_sync(self):
        """Linke Knöpfe nachführen."""
        nav = self.navigation
        sicht = nav.isVisible()
        for key, b in self._links.items():
            if key == self.UNTERFUNKTION:
                unter = nav.unterfunktion_titel()
                b.setVisible(bool(unter)); b.setChecked(sicht and nav.unterfunktion_sichtbar())
                if unter:
                    b.setToolTip(unter)
                continue
            b.setChecked(sicht and nav.aktuelle_seite in self._links_felder(key))


    UNTERFUNKTION = "Fenster"                                                    # der Knopf der offenen Unterfunktion (Zusatzfenster, Bereich „Formatierung“)
    KI = "KI"                                                                    # der Knopf des KI-Chats
    UMSCHLAEGE = "Umschläge"                                                     # der Knopf der Seite „Umschläge“ (darauf auch „Etiketten …“)

    def _leiste_rechts(self):
        """Schmale Leiste rechts: Die drei Reiter der Schreibhilfe (Prüfen, Lesen, Schreiben) und „KI“ (der KI-Chat) schalten die Seitenleiste um,
        darunter die Bereiche aus dem Katalog, die in der Randleiste stehen (Formatvorlagen, Auswahl), und „Umschläge“ (mit den Etiketten).
        Die selteneren Bereiche (Schutz, XML-Struktur, Sicherung) stehen im Titelmenü „▾“ der Bereiche.
        Ganz unten steht, solange eine Unterfunktion (zum Beispiel „Rahmen und Schattierung“) offen ist, ihr eigener Knopf."""
        leiste = rahmen("flach", name="leisteRechts")
        leiste.setFixedWidth(BREITE_SCHIENE)
        v = _spalte("panel", leiste)
        self._rechts = {}
        self.andockung = Andockung(self, self.sidebar, leiste)
        self.sidebar.anheftung = self.andockung                     # die Nadel im Kopf der Felder findet sie darüber
        v.addWidget(self.andockung.griff)
        # gleiche sichtbare Symbolgröße wie links (dort füllen die Zeichnungen ~18 px von 22): Haken, KI-Plus und Chat sind kleiner gezeichnet und bekommen mehr Platz
        px_rechts = {"haken": ICON_KNOPF_GROSS, "assistent": ICON_ASSISTENT, "chat": ICON_LISTE, "brille": ICON_MITTEL, "stift": ICON_MITTEL}
        bereiche = tuple((b.schluessel, b.symbol, b.titel) for b in bereichskatalog.BEREICHE if b.in_randleiste)
        for name, sym, tip in (("Prüfen", "haken", "Prüfen — die Funde der Schreibhilfe"), ("Lesen", "brille", "Lesen — Lesehilfe, Vorlesen"),
                               ("Schreiben", "stift", "Schreiben — Schalter, Textbausteine, Sprache"),
                               (self.KI, "assistent", "KI — Chat mit Schnellknöpfen, Übersetzen, KI-Aktionen"), *bereiche,
                               (self.UMSCHLAEGE, "briefumschlag", "Umschläge und Etiketten"), (self.UNTERFUNKTION, "sliders-horizontal", "Unterfunktion")):
            b = werkzeugknopf("fest", symbol=sym, symbolgroesse=px_rechts.get(sym, ICON_MITTEL), symbol_merken=True, symbol_einpassen=True, tooltip=tip, name=name,
                              umschaltbar=True, groesse=GROESSE_KNOPF_SCHIENE, flach=False, aktion=lambda n=name: self._rechts_klick(n))
            if name in (bereiche[0][0], self.UNTERFUNKTION):
                v.addSpacing(_A_MITTEL)
            v.addWidget(b)
            self._rechts[name] = b
        v.addStretch(1)
        self.sidebar.bereich_geaendert.connect(lambda _i: self._rechts_sync())
        self._rechts_sync()
        return leiste


    @staticmethod
    def _bereichsschluessel() -> tuple:
        """Schlüssel der Seitenbereiche."""
        return tuple(b.schluessel for b in bereichskatalog.BEREICHE)


    def _rechts_klick(self, name: str):
        """Ein Knopf der Leiste: öffnet die Seitenleiste auf dem Reiter; ein zweiter Klick auf denselben Reiter schließt sie wieder."""
        if name == self.UNTERFUNKTION:                                           # der Knopf bleibt, solange die Unterfunktion offen ist: ein Klick kehrt zu ihr zurück; steht sie schon vorn, schließt er sie
            if self.sidebar.unterfunktion_sichtbar():
                self.sidebar.unterfunktion_schliessen()
            else:
                if self.sidebar.isHidden():
                    self.toggle_sidebar()
                self.sidebar.unterfunktion_zeigen()
            self._rechts_sync()
            return
        if name in self._bereichsschluessel():
            self.sidebar.bereich_waehlen(name)
            self._rechts_sync()
            return
        if name == self.UMSCHLAEGE:                                              # ein zweiter Klick auf die offene Seite schließt die Seitenleiste
            if not self.sidebar.isHidden() and self.sidebar.umschlag_vorn():
                self.toggle_sidebar()
            else:
                if self.sidebar.isHidden():
                    self.toggle_sidebar()
                self.sidebar.zeige_umschlag()
            self._rechts_sync()
            return
        ist_chat = name == self.KI
        schon_da = (not self.sidebar.isHidden() and ((ist_chat and self.sidebar.stapel.currentIndex() == 1)
                    or (not ist_chat and self.sidebar.stapel.currentIndex() == 0 and self.sidebar.aktueller_reiter == name)))
        if schon_da:
            self.toggle_sidebar()
        else:
            if self.sidebar.isHidden():
                self.toggle_sidebar()
            self.sidebar.zeige_bereich(1) if ist_chat else self.sidebar.zeige_reiter(name)
        self._rechts_sync()


    def _rechts_sync(self):
        """Rechte Knöpfe nachführen."""
        sicht = not self.sidebar.isHidden()
        i = self.sidebar.stapel.currentIndex()
        unter = self.sidebar.unterfunktion_titel()
        for name, b in self._rechts.items():
            if name == self.UNTERFUNKTION:
                b.setVisible(bool(unter) and not self.sidebar.unterfunktion_ist_bereich()); b.setChecked(self.sidebar.unterfunktion_sichtbar())
                if unter:
                    b.setToolTip(unter)
                continue
            if name in self._bereichsschluessel():
                b.setChecked(self.sidebar.aktueller_bereich() == name)
                continue
            if name == self.UMSCHLAEGE:
                b.setChecked(sicht and self.sidebar.umschlag_vorn())
                continue
            an = sicht and ((name == self.KI and i == 1) or (name != self.KI and i == 0 and self.sidebar.aktueller_reiter == name))
            b.setChecked(an)
