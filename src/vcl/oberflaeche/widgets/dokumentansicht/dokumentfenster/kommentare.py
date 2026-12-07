"""Navigationsleiste, Feld Kommentare: Liste, Sortierung und Anzeige, Kommentar bearbeiten und neu anlegen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import ANZEIGE, SCHRIFT, SORTIERUNG, TITEL
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_TEXT_MITTEL
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_hilfen import KommentarKarte
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, rollflaeche
from PySide6.QtGui import QActionGroup
from PySide6.QtWidgets import QPlainTextEdit, QWidget
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from writer.kommentarwerkzeuge import karten_pt
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen


class NavigationKommentare:
    # ---- Kommentare --------------------------------------------------------------------------------------------------
    """Seite Kommentare der Seitenleiste."""
    def _bau_kommentare(self) -> PanelRahmen:
        """Seite aufbauen."""
        m = MenueListe(self)
        gs = QActionGroup(m); gs.setExclusive(True)
        for key, text in SORTIERUNG:
            m.eintrag(text, lambda k=key: self._sortieren(k), haken=key == self.sortierung, gruppe=gs)
        m.trenner()
        sub = m.untermenue("Kommentare anzeigen")
        ga = QActionGroup(sub); ga.setExclusive(True)
        for key, text in ANZEIGE:
            sub.eintrag(text, lambda k=key: self._anzeigen(k), haken=key == self.anzeige, gruppe=ga)
        m.trenner()
        sg2 = m.untermenue("Schriftgröße")
        gz = QActionGroup(sg2); gz.setExclusive(True)
        aktuell_k = self._einstellung("kommentare/schrift", "mittel")
        for key, text, _pt in SCHRIFT:
            sg2.eintrag(text, lambda k=key: self._kommentar_schrift(k), haken=key == aktuell_k, gruppe=gz)
        m.trenner()
        m.eintrag("Kommentar zum Dokument hinzufügen", self._neu_zeigen)
        r = PanelRahmen(TITEL["kommentare"], "ellipsis", m, knoepfe=(("plus", "Kommentar hinzufügen", self._neu_zeigen),))
        self._karten: list[KommentarKarte] = []
        host = QWidget(); self._karten_layout = _spalte("inhalt", host)
        self._karten_layout.addStretch(1)
        self.kommentar_leer = hinweis_label("Das Dokument enthält keine Kommentare.")
        self._karten_layout.insertWidget(0, self.kommentar_leer)
        sc = rollflaeche(host)
        r.inhalt.addWidget(sc, 1)
        # Eingabe eines neuen Kommentars
        self.neu_feld = rahmen("flach"); nv = _spalte("standard", self.neu_feld)
        self.neu_text = QPlainTextEdit(); self.neu_text.setPlaceholderText("Geben Sie Ihren Kommentar hier ein"); self.neu_text.setFixedHeight(HOEHE_TEXT_MITTEL)
        nv.addWidget(self.neu_text)
        nz = _reihe("standard")
        self.neu_ok = knopf("standard", "Kommentar hinzufügen", aktiv=False)
        ab = knopf("standard", "Abbrechen")
        nz.addWidget(self.neu_ok); nz.addWidget(ab); nz.addStretch(1)
        nv.addLayout(nz)
        self.neu_feld.hide()
        r.inhalt.addWidget(self.neu_feld)
        self.neu_text.textChanged.connect(lambda: self.neu_ok.setEnabled(bool(self.neu_text.toPlainText().strip())))
        self.neu_ok.clicked.connect(self._neu_speichern)
        ab.clicked.connect(self._neu_schliessen)
        return r

    def _kommentar_schrift(self, key: str) -> None:
        """Schriftgröße der Kommentare: in den Karten hier und in den Blasen am Seitenrand."""
        self._merke("kommentare/schrift", key)
        if self.fenster is not None:
            for t in self.fenster._doc_tabs():
                t.editor._blasen_cache = (None, [])
                t.editor.ansicht.update()
                fl = getattr(t.editor, "_blasen_flaeche", None)
                if fl is not None:
                    fl.update()
        self._kommentare()

    def kommentar_bearbeiten(self, kid: int) -> None:
        """Den Kommentar in seiner Karte bearbeiten (Doppelklick auf die Blase oder „Bearbeiten“)."""
        self._bearbeite = kid
        self.show(); self.zeige_tab("kommentare")
        self._kommentare()
        for k in self._karten:
            if k.kid == kid and hasattr(k, "eingabe"):
                k.eingabe.setFocus()

    def _bearbeiten_speichern(self, kid: int, text: str) -> None:
        """Bearbeiteten Kommentar speichern."""
        ed = self.get_editor()
        if ed is not None and text:
            ed.kommentar_text_setzen(kid, text)
        self._bearbeite = None
        self._kommentare()

    def _bearbeiten_abbrechen(self) -> None:
        """Bearbeitung abbrechen."""
        self._bearbeite = None
        self._kommentare()

    def _sortieren(self, key: str) -> None:
        """Sortierung wählen."""
        self.sortierung = key; self._kommentare()

    def _anzeigen(self, key: str) -> None:
        """Anzeigefilter wählen."""
        self.anzeige = key; self._kommentare()

    def _neu_zeigen(self) -> None:
        """Eingabe für neuen Kommentar zeigen."""
        self.show(); self.zeige_tab("kommentare")
        self.neu_feld.show(); self.neu_text.setFocus()

    def _neu_schliessen(self) -> None:
        """Eingabe schließen."""
        self.neu_text.clear(); self.neu_feld.hide()

    def _neu_speichern(self) -> None:
        """Neuen Kommentar speichern."""
        ed = self.get_editor()
        text = self.neu_text.toPlainText().strip()
        if ed is None or not text:
            return
        if ed.kommentar_neu(text) is None:
            if self.fenster is not None:
                self.fenster.statusBar().showMessage("Zum Kommentieren Text markieren oder in ein Wort klicken.", 5000)
            return
        self._neu_schliessen()
        self._kommentare()

    def _kommentare(self) -> None:
        """Kommentarkarten neu aufbauen."""
        for k in self._karten:
            self._karten_layout.removeWidget(k); k.hide(); k.setParent(None); k.deleteLater()
        self._karten = []
        ed = self.get_editor()
        eintraege = []
        if ed is not None:
            for b in ed.kommentar_bereiche():
                k = ed.kommentare.get(int(b["wert"]))
                if k is None:
                    continue
                if self.anzeige == "offen" and k.get("geloest") or self.anzeige == "geloest" and not k.get("geloest"):
                    continue
                eintraege.append((b, k))
        schluessel = {"neu": (lambda e: e[1].get("datum", ""), True), "alt": (lambda e: e[1].get("datum", ""), False),
                      "az": (lambda e: e[1].get("autor", "").lower(), False), "za": (lambda e: e[1].get("autor", "").lower(), True),
                      "oben": (lambda e: e[0]["von"], False), "unten": (lambda e: e[0]["von"], True)}[self.sortierung]
        eintraege.sort(key=schluessel[0], reverse=schluessel[1])
        for i, (b, k) in enumerate(eintraege):
            karte = KommentarKarte(b, k, ed, self.aktualisieren, karten_pt(self._einstellung("kommentare/schrift", "mittel")),
                                   bearbeiten=int(b["wert"]) == self._bearbeite, speichern=self._bearbeiten_speichern,
                                   abbrechen=self._bearbeiten_abbrechen, bearbeite_los=self.kommentar_bearbeiten)
            self._karten_layout.insertWidget(i, karte)
            self._karten.append(karte)
        gesamt = len(ed.kommentare) if ed is not None else 0
        self.kommentar_leer.setVisible(not self._karten)
        self.kommentar_leer.setText("Das Dokument enthält keine Kommentare." if not gesamt else "Keine Kommentare in dieser Ansicht.")
