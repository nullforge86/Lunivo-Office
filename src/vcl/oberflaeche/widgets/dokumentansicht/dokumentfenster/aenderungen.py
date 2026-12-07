"""Navigationsleiste, Felder Änderungen und Fuß-/Endnoten: Karten je Änderung und Note mit ihren Befehlen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_VERFOLGEN_KNOPF, HOEHE_FELD, PADDING_MARKE, RADIUS_MARKE, RasterSpalte, SCHRIFT_KLEIN
from vcl.oberflaeche.widgets.bausteine.farben import FUSSNOTE_VIOLETT, Farbe, als_karte, eigenschaft
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen
from PySide6.QtWidgets import QFrame, QLabel
from PySide6.QtCore import Qt
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import TITEL
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_hilfen import _datum
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, marke_faerben
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen


class NavigationAenderungen:
    """Seiten Änderungen und Noten der Seitenleiste."""
    def _bau_aenderungen(self) -> PanelRahmen:
        """Seite Änderungen aufbauen."""
        m = MenueListe(self)
        m.eintrag("Alle Änderungen annehmen", lambda: self._befehl("aenderungenUebernehmen"))
        m.eintrag("Alle Änderungen ablehnen", lambda: self._befehl("aenderungenVerwerfen"))
        r = PanelRahmen(TITEL["aenderungen"], "ellipsis", m)
        zeile = _reihe("standard")
        zeile.addWidget(QLabel("Änderungen verfolgen"), 1)
        self.verfolgen_knopf = knopf("standard", umschaltbar=True, tooltip="Jede Änderung am Text wird festgehalten; Sie nehmen sie hier an oder lehnen sie ab",
                                     name="Änderungen verfolgen", aktion=lambda: (self._befehl("verfolgen"), self._verfolgen_zeigen()))
        self.verfolgen_knopf.setFixedWidth(BREITE_VERFOLGEN_KNOPF)
        zeile.addWidget(self.verfolgen_knopf)
        r.inhalt.addLayout(zeile)
        self._aend_layout, self._aend_leer = self._kartenfeld(r, "Keine Änderungen. Schalten Sie „Änderungen verfolgen“ ein: Dann erscheint hier jede Änderung am Text, und Sie nehmen sie an oder lehnen sie ab.")
        self._aend_karten: list[QFrame] = []
        return r

    def _befehl(self, name: str) -> None:
        """Befehl des Fensters ausführen."""
        if self.fenster is not None:
            self.fenster.befehle.tun(name)
            self.aktualisieren()

    def _verfolgen_zeigen(self) -> None:
        """Stand der Nachverfolgung anzeigen."""
        an = bool(self.fenster.befehle.zustand("verfolgen")) if self.fenster is not None else False
        self.verfolgen_knopf.setChecked(an)
        self.verfolgen_knopf.setText("an" if an else "aus")
        eigenschaft(self.verfolgen_knopf, rolle="schalter_an")

    def _bau_noten(self) -> PanelRahmen:
        """Seite Noten aufbauen."""
        r = PanelRahmen(TITEL["noten"])
        zeile = _reihe("standard")
        for text, befehl in (("＋ Fußnote", "fussnote"), ("＋ Endnote", "endnote")):
            b = knopf("standard", text, tooltip="Fügt an der Schreibmarke eine " + text[2:] + " ein", name=text, aktion=lambda n=befehl: self._befehl(n))
            b.setMinimumHeight(HOEHE_FELD)
            zeile.addWidget(b)
        zeile.addStretch(1)
        r.inhalt.addLayout(zeile)
        self._noten_layout, self._noten_leer = self._kartenfeld(r, "Keine Noten. Setzen Sie die Schreibmarke an die Stelle im Text und klicken Sie auf „＋ Fußnote“ oder „＋ Endnote“.")
        self._noten_karten: list[QFrame] = []
        return r

    @staticmethod
    def _karte(titel: str, text: str, farbe: str, kopf_rechts: str = "") -> tuple[QFrame, RasterSpalte]:
        """Karte für einen Eintrag."""
        k = rahmen("flach", name="sKarte")
        als_karte(k, "kompakt")
        v = _spalte("panel", k)
        kopf = _reihe("standard")
        chip = QLabel(titel); marke_faerben(chip, farbe, Farbe.WEISS, "font-weight: bold; font-size: " f"{SCHRIFT_KLEIN}" "pt; padding: " f"{PADDING_MARKE}" "; border-radius: " f"{RADIUS_MARKE}" "px;")
        kopf.addWidget(chip); kopf.addStretch(1)
        if kopf_rechts:
            d = QLabel(kopf_rechts); hinweis_stil(d, zusatz="font-size: " f"{SCHRIFT_KLEIN}" "pt;"); kopf.addWidget(d)
        v.addLayout(kopf)
        t = QLabel(text); t.setWordWrap(True); t.setTextInteractionFlags(Qt.TextSelectableByMouse)
        v.addWidget(t)
        return k, v

    def _aenderungen_und_noten(self) -> None:
        """Karten neu aufbauen."""
        for kk in self._aend_karten + self._noten_karten:
            kk.hide(); kk.setParent(None); kk.deleteLater()
        self._aend_karten, self._noten_karten = [], []
        self._verfolgen_zeigen()
        ed = self.get_editor()
        if ed is None:
            self._aend_leer.show(); self._noten_leer.show()
            return
        text_ges = ed.dokumenttext()
        for i, b in enumerate(ed.aenderungen()):
            ins = b["wert"] == "ins"
            autor, datum = b["autor"] or "?", b["datum"] or ""
            k, v = self._karte("Eingefügt" if ins else "Gelöscht", f"„{text_ges[b['von']:b['bis']][:120]}“", Farbe.AN if ins else Farbe.ROT,
                               f"{autor} · {_datum(datum)}")
            z = _reihe("standard")
            for text, fn in (("Zeigen", lambda b=b: (ed.bereich_waehlen(b["von"], b["bis"]), ed.marke_zeigen(), ed.fokus_setzen())),
                             ("Annehmen", lambda b=b: self._aend_aktion("aenderung_an", b)), ("Ablehnen", lambda b=b: self._aend_aktion("aenderung_ab", b))):
                z.addWidget(knopf("standard", text, aktion=fn))
            z.addStretch(1); v.addLayout(z)
            self._aend_layout.insertWidget(i, k); self._aend_karten.append(k)
        self._aend_leer.setVisible(not self._aend_karten)
        zaehler = {"f": 0, "e": 0}
        for i, st in enumerate(ed.noten_stellen()):
            zaehler[st["art"]] += 1
            txt = ed.noten[st["art"]].get(st["id"], "")
            k, v = self._karte(("Fußnote " if st["art"] == "f" else "Endnote ") + str(zaehler[st["art"]]), txt or "(leer)", Farbe.AKZENT if st["art"] == "f" else FUSSNOTE_VIOLETT)
            z = _reihe("standard")
            for text, fn in (("Zeigen", lambda st=st: (ed.bereich_waehlen(st["von"], st["bis"]), ed.marke_zeigen(), ed.fokus_setzen())),
                             ("Bearbeiten", lambda st=st: self._aend_aktion("note_bearbeiten", st)), ("Löschen", lambda st=st: self._aend_aktion("note_weg", st))):
                z.addWidget(knopf("standard", text, aktion=fn))
            z.addStretch(1); v.addLayout(z)
            self._noten_layout.insertWidget(i, k); self._noten_karten.append(k)
        self._noten_leer.setVisible(not self._noten_karten)

    def _aend_aktion(self, name: str, daten: dict) -> None:
        """Aktion einer Änderungskarte ausführen."""
        if self.aktion is not None:
            self.aktion(name, daten)
