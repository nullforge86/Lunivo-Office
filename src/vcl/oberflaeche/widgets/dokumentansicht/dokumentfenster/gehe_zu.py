"""Suchen und Ersetzen, Reiter „Gehe zu“ wie in der Vorlage: die Elemente, das Eingabefeld mit Hinweis, unten Zurück, Weiter und Schließen."""
from __future__ import annotations

from writer.dokumentansicht.navigation import gehe_zu_eingabe_titel, gehe_zu_element, gehe_zu_elemente, gehe_zu_hat_elemente
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_werte import KNOPF_H
from PySide6.QtWidgets import QLabel, QListWidget, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import SUCHEN_ELEMENTE_ZUGABE
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, zeilenfeld


class SuchenGeheZu:
    # ---- Aufbau: Gehe zu ---------------------------------------------------------------------------------------------------------
    """Reiter „Gehe zu“."""
    def _bau_gehe_zu(self) -> QWidget:
        """Reiter aufbauen."""
        w = QWidget(); v = _spalte("standard", w)
        self.elemente = QListWidget(); self.elemente.addItems(list(gehe_zu_elemente())); self.elemente.setCurrentRow(0)
        self.elemente.setAccessibleName("Gehe zu Element")
        self.elemente.setMinimumHeight(self.elemente.sizeHintForRow(0) * len(gehe_zu_elemente()) + SUCHEN_ELEMENTE_ZUGABE)          # alle Elemente ohne Rollen
        v.addWidget(self.elemente)
        self.eingabe = zeilenfeld("frei"); self.eingabe.setMinimumHeight(KNOPF_H)
        self.eingabe_titel = QLabel(gehe_zu_eingabe_titel("Seite")); self.eingabe_titel.setBuddy(self.eingabe)
        v.addWidget(self.eingabe_titel); v.addWidget(self.eingabe)
        hilfe = QLabel("Geben Sie + und – ein, um sich relativ zur derzeitigen Position zu bewegen.\nBeispiel: Mit +4 springen Sie um vier "
                       "Elemente weiter.")
        hilfe.setWordWrap(True); hinweis_stil(hilfe); v.addWidget(hilfe)
        self.gehe_meldung = QLabel(); hinweis_stil(self.gehe_meldung); self.gehe_meldung.setWordWrap(True)
        v.addWidget(self.gehe_meldung)
        z = _reihe("standard")
        self.zurueck = knopf("standard", "Zurück"); self.gehe_weiter = knopf("standard", "Weiter"); eigenschaft(self.gehe_weiter, hervorgehoben=True)
        self.gehe_weiter.setDefault(True)
        z.addStretch(1)
        for k in (self.zurueck, self.gehe_weiter, knopf("standard", "Schließen", aktion=self.schliessen.emit)):
            z.addWidget(k)
        v.addLayout(z); v.addStretch(1)
        self.elemente.currentTextChanged.connect(self._element_gewaehlt)
        self.eingabe.textChanged.connect(lambda t: self.gehe_weiter.setText("Gehe zu" if t.strip() else "Weiter"))
        self.eingabe.textChanged.connect(lambda _t: self.zurueck.setEnabled(not self.eingabe.text().strip()))
        self.eingabe.returnPressed.connect(lambda: self.gehe(1))
        self.zurueck.clicked.connect(lambda: self.gehe(-1)); self.gehe_weiter.clicked.connect(lambda: self.gehe(1))
        return w

    def _element_gewaehlt(self, t: str) -> None:
        """Beschriftung zum gewählten Element anpassen."""
        self.eingabe_titel.setText(gehe_zu_eingabe_titel(t)); self.gehe_meldung.clear()

    def gehe(self, richtung: int) -> None:
        """Zum Ziel springen."""
        ed = self.get_editor()
        if ed is None:
            return
        art = self.elemente.currentItem().text() if self.elemente.currentItem() else "Seite"
        if not gehe_zu_element(ed.kennung, art, self.eingabe.text(), richtung):            # das Framework meldet den Sprung, die Ansicht zeigt die Stelle
            self.gehe_meldung.setText(f"Kein Element „{art}“ an dieser Stelle." if gehe_zu_hat_elemente(ed.kennung, art)
                                      else f"Das Dokument enthält kein Element „{art}“.")
            return
        self.gehe_meldung.clear()
        ed.fokus_setzen()
