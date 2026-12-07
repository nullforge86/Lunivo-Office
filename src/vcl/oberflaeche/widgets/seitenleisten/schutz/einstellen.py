"""Die Ansicht ohne laufenden Schutz: Formatierung beschränken, Art des Schutzes wählen, Ausnahmen freigeben, „Schutz starten …“."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QButtonGroup, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownTaste, haken_haken as haken, knopf_knopf as knopf, option_option as option
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.zustaende import UmbruchSchalter, abschnittstitel, reihe, spalte
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.funktionen.schutz import schutzsteuerung as zustand, schutztexte as texte

from .aktionen import formate_einstellen, formate_umschalten, melden, naechster_bereich, starten as schutz_anfangen


class EinstellenAnsicht(QWidget):
    """Ansicht zum Einrichten des Dokumentschutzes."""
    def __init__(self, panel):
        """Baut EinstellenAnsicht auf."""
        super().__init__()
        self.panel = panel
        v = spalte("standard", self)
        self._formate_bauen(v)
        self._arten_bauen(v)
        self._ausnahmen_bauen(v)
        v.addWidget(abschnittstitel(texte.GRUPPE_START))
        self.starten = knopf("gross", texte.STARTEN, aktion=self._starten)
        v.addWidget(self.starten, 0, Qt.AlignLeft)
        v.addStretch(1)
        self._wahl_zeigen()

    def _formate_bauen(self, v) -> None:
        """Abschnitt Formatierung."""
        v.addWidget(abschnittstitel(texte.GRUPPE_FORMATE))
        self.formate = UmbruchSchalter(texte.FORMATE)
        self.formate.toggled.connect(lambda an: formate_umschalten(self.panel.fenster, self.panel.kennung(), an))
        v.addWidget(self.formate)
        self.einstellungen = knopf("gross", texte.EINSTELLUNGEN,
                                   aktion=lambda: formate_einstellen(self.panel.fenster, self.panel.kennung()))
        v.addWidget(self.einstellungen, 0, Qt.AlignLeft)

    def _arten_bauen(self, v) -> None:
        """Abschnitt Bearbeitungsart."""
        v.addWidget(abschnittstitel(texte.GRUPPE_BEARBEITUNG))
        self.einstellen = UmbruchSchalter(texte.EINSTELLEN)
        self.einstellen.toggled.connect(lambda _an: self._wahl_zeigen())
        v.addWidget(self.einstellen)
        self.gruppe = QButtonGroup(self)
        self.wahl = {}
        for schluessel, text in texte.ARTEN:
            o = option("standard", text, name=text, gruppe=self.gruppe, aktion=lambda _an: self._wahl_zeigen())
            self.wahl[schluessel] = o
            v.addWidget(o)
        self.wahl[texte.ARTEN[0][0]].setChecked(True)

    def _ausnahmen_bauen(self, v) -> None:
        """Abschnitt Ausnahmen."""
        self.ausnahmen = QWidget(); a = spalte("standard", self.ausnahmen)
        a.addWidget(hinweis_label(texte.AUSNAHMEN))
        a.addWidget(abschnittstitel(texte.GRUPPEN))
        zeile = reihe("standard")
        self.jeder = haken("standard", texte.JEDER, aktion=self._freigeben)
        zeile.addWidget(self.jeder, 1)
        taste = DropdownTaste("")
        taste.setAccessibleName(texte.BEREICH_LISTE)
        menue = MenueListe(taste)
        taten = {"naechster": lambda: naechster_bereich(self.panel.fenster, self.panel.kennung()),
                 "alle": self.panel.alle_hervorheben,
                 "entfernen": lambda: melden(self.panel.fenster, zustand.freigaben_entfernen(self.panel.kennung()))}
        for schluessel, text in texte.JEDER_MENUE:
            menue.eintrag(text, taten[schluessel])
        taste.menue_setzen(menue)
        zeile.addWidget(taste)
        a.addLayout(zeile)
        v.addWidget(self.ausnahmen)

    def art(self) -> str:
        """Gewählte Schutzart."""
        return next(s for s, o in self.wahl.items() if o.isChecked())

    def _wahl_zeigen(self) -> None:
        """Felder je nach Wahl freigeben."""
        if not hasattr(self, "starten"):
            return
        an = self.einstellen.isChecked()
        for o in self.wahl.values():
            o.setEnabled(an)
        self.ausnahmen.setVisible(an and self.art() in texte.MIT_AUSNAHMEN)
        self.starten.setEnabled(an)

    def _freigeben(self, an: bool) -> None:
        """Bereich freigeben."""
        melden(self.panel.fenster, zustand.bereich_freigeben(self.panel.kennung(), an))

    def _starten(self) -> None:
        """Schutz anwenden."""
        schutz_anfangen(self.panel.fenster, self.panel.kennung(), self.art())

    def zeigen(self, z) -> None:
        """Schutzstand anzeigen."""
        for feld, wert in ((self.formate, z.formate), (self.jeder, z.marke_im_freien_bereich)):
            feld.blockSignals(True); feld.setChecked(wert); feld.blockSignals(False)
        self.einstellungen.setEnabled(z.formate)
        self._wahl_zeigen()
