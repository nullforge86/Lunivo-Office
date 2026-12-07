"""Die Ansicht bei laufendem Schutz: was gilt, die bearbeitbaren Bereiche (anspringen, auflisten, hervorheben) und das Beenden."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidget, QListWidgetItem, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_KURZ
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte
from writer.funktionen.schutz import schutzsteuerung as zustand, schutztexte as texte

from .aktionen import beenden, naechster_bereich


class GeschuetztAnsicht(QWidget):
    """Ansicht bei aktivem Schutz."""
    def __init__(self, panel):
        """Baut GeschuetztAnsicht auf."""
        super().__init__()
        self.panel = panel
        v = spalte("standard", self)
        self.erklaerung = hinweis_label("")
        v.addWidget(self.erklaerung)
        self.bereiche = QWidget(); b = spalte("standard", self.bereiche)
        b.addWidget(knopf("gross", texte.NAECHSTER, aktion=lambda: naechster_bereich(panel.fenster, panel.kennung())))
        b.addWidget(knopf("gross", texte.ALLE_ZEIGEN, aktion=panel.alle_hervorheben))
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_KURZ); self.liste.setAccessibleName(texte.BEREICH_LISTE)
        self.liste.itemClicked.connect(lambda it: zustand.bereich_waehlen(panel.kennung(), it.data(Qt.UserRole)))
        b.addWidget(self.liste)
        self.hervorheben = haken("standard", texte.HERVORHEBEN, an=True, aktion=panel.hervorheben_setzen)
        b.addWidget(self.hervorheben)
        v.addWidget(self.bereiche)
        self.beenden = knopf("gross", texte.DEAKTIVIEREN, aktion=lambda: beenden(panel.fenster, panel.kennung()))
        v.addWidget(self.beenden, 0, Qt.AlignLeft)
        v.addStretch(1)

    def zeigen(self, z) -> None:
        """Erklärung zum Schutz anzeigen."""
        saetze = [texte.ERKLAERUNG[z.art]] + ([texte.FORMATE_AKTIV] if z.formate else [])
        self.erklaerung.setText("\n".join(saetze))
        self.bereiche.setVisible(z.art in texte.MIT_AUSNAHMEN)
        eintraege = [(b.nummer, texte.bereich_zeile(b.vorschau, b.absaetze)) for b in zustand.freie_bereiche(self.panel.kennung())]
        if eintraege != [(self.liste.item(i).data(Qt.UserRole), self.liste.item(i).text()) for i in range(self.liste.count())]:
            self.liste.clear()
            for nummer, text in eintraege:
                it = QListWidgetItem(text); it.setData(Qt.UserRole, nummer); self.liste.addItem(it)
