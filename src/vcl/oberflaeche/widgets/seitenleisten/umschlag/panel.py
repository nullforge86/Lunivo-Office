"""Die Seite „Umschläge“ der rechten Seitenleiste, von oben nach unten: die Anschriften („Weglassen“ steht in der Zeile des Absenders),
Vorschau und Einzug nebeneinander, darunter „Drucken“ und „Optionen“ in einer Zeile, „Zu Dokument hinzufügen“ und „Etiketten …“ (das Fenster
für einen Etikettenbogen, der zweite Teil der Sendungen)."""
from __future__ import annotations

import dataclasses

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_UMSCHLAG_ABSENDER, HOEHE_UMSCHLAG_EMPFAENGER, HOEHE_UMSCHLAG_VORSCHAU
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, abschnittstitel, reihe, rollflaeche, spalte
from writer.funktionen.umschlag import UmschlagEingaben, umschlagwerte as w

from .aktionen import drucken, hinzufuegen, optionen
from .bilder import einzug_vorschau, umschlag_vorschau
from .felder import anschrift_feld

ANTEIL_VORSCHAU, ANTEIL_EINZUG = 2, 1                         # die Vorschau bekommt doppelt so viel Breite wie das Einzugsbild


def _block(titel: str, inhalt: QWidget) -> QWidget:
    """Überschrift mit ihrem Element dicht darunter."""
    block = QWidget(); v = spalte("eng", block)
    v.addWidget(abschnittstitel(titel))
    v.addWidget(inhalt)
    return block


class UmschlagPanel(PanelRahmen):
    """Bereich zum Erstellen eines Umschlags."""
    def __init__(self, fenster):
        """Baut UmschlagPanel auf."""
        super().__init__(w.TITEL)
        self.fenster = fenster
        b = fenster.benutzerdaten()
        self.e = UmschlagEingaben(absender="\n".join(x for x in (b["name"], b["strasse"], b["plz_ort"]) if x))
        self.merker: dict = {}                                       # Werte der Schriftart-Fenster je Anschrift
        inhalt = QWidget(); v = spalte("inhalt", inhalt)
        self.empfaenger = anschrift_feld(self.e.empfaenger, HOEHE_UMSCHLAG_EMPFAENGER, "Empfängeradresse")
        v.addWidget(_block("Empfänger(adresse)", self.empfaenger))
        v.addWidget(self._absenderblock())
        v.addWidget(self._bilderzeile())
        v.addWidget(hinweis_label(w.HINWEIS_DRUCKFACH))
        v.addWidget(self._knopfblock())
        v.addStretch(1)
        self.inhalt.addWidget(rollflaeche(inhalt), 1)
        self.empfaenger.textChanged.connect(self._texte)
        self.absender.textChanged.connect(self._texte)

    def _absenderblock(self) -> QWidget:
        """Block des Absenders."""
        block = QWidget(); v = spalte("eng", block)
        kopf = reihe("eng")
        kopf.addWidget(abschnittstitel("Absenderadresse"))
        kopf.addStretch(1)
        self.weglassen = haken("standard", "Weglassen", aktion=self._weglassen)
        kopf.addWidget(self.weglassen)
        v.addLayout(kopf)
        self.absender = anschrift_feld(self.e.absender, HOEHE_UMSCHLAG_ABSENDER, "Absenderadresse")
        v.addWidget(self.absender)
        return block

    def _bilderzeile(self) -> QWidget:
        """Zeile mit den Vorschauen."""
        zeile = QWidget(); h = reihe("inhalt", zeile)
        self.vorschau = umschlag_vorschau(lambda: self.e, HOEHE_UMSCHLAG_VORSCHAU)
        self.einzug = einzug_vorschau(lambda: self.e, HOEHE_UMSCHLAG_VORSCHAU)
        h.addWidget(_block("Vorschau", self.vorschau), ANTEIL_VORSCHAU)
        h.addWidget(_block("Einzug", self.einzug), ANTEIL_EINZUG)
        return zeile

    def _knopfblock(self) -> QWidget:
        """Block der Knöpfe."""
        block = QWidget(); v = spalte("standard", block)
        zeile = reihe("standard")
        zeile.addWidget(knopf("gross", "Drucken", aktion=lambda: drucken(self.fenster, self.e)), 1)
        zeile.addWidget(knopf("gross", "Optionen …", aktion=self._optionen), 1)
        v.addLayout(zeile)
        v.addWidget(knopf("gross", "Zu Dokument hinzufügen", aktion=lambda: hinzufuegen(self.fenster, self.e)))
        v.addWidget(knopf("gross", "Etiketten …", aktion=lambda: self.fenster.befehle.tun("etiketten")))
        return block

    def _texte(self) -> None:
        """Anschriften übernehmen."""
        self.e = dataclasses.replace(self.e, empfaenger=self.empfaenger.toPlainText(), absender=self.absender.toPlainText())
        self.vorschau.update()

    def _weglassen(self, an: bool) -> None:
        """Absender weglassen."""
        self.e.weglassen = an
        self.absender.setEnabled(not an)
        self.vorschau.update()

    def _optionen(self) -> None:
        """Optionen öffnen."""
        self.e = optionen(self, self.fenster, self.e, self.merker)
        self.vorschau.update()
        self.einzug.update()
