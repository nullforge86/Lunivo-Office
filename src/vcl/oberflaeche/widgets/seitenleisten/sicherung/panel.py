"""Die Seite „Sicherungsverwaltung“ der rechten Seitenleiste: die früheren Fassungen des offenen Dokuments und der Sicherungsordner."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidget, QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_HOCH
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.seitenleisten.bereiche import BereichSeite
from writer.funktionen.seitenbereiche import bereichskatalog
from writer.funktionen.sicherung import sicherungsaktionen, sicherungswerte as w

from .aktionen import fassung_oeffnen, fassungen_loeschen, ordner_oeffnen


class SicherungPanel(BereichSeite):
    """Bereich mit den Sicherungskopien."""
    def __init__(self, fenster, leiste):
        """Baut SicherungPanel auf."""
        super().__init__(leiste, bereichskatalog.SICHERUNG)
        self.fenster = fenster
        v = self.inhalt
        v.addWidget(hinweis_label(w.HINWEIS))
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_HOCH)
        self.liste.setAccessibleName("Frühere Fassungen")
        v.addWidget(self.liste, 1)
        self.leer = hinweis_label("")
        v.addWidget(self.leer)
        self.oeffnen = knopf("gross", "Fassung öffnen", aktion=self._oeffnen)
        v.addWidget(self.oeffnen)
        self.loeschen = knopf("gross", w.LOESCHEN, aktion=self._loeschen)
        v.addWidget(self.loeschen)
        self.alle = knopf("gross", w.ALLE_LOESCHEN, aktion=self._alle_loeschen)
        v.addWidget(self.alle)
        v.addWidget(knopf("gross", "Sicherungsordner öffnen", aktion=ordner_oeffnen))
        self.liste.itemActivated.connect(lambda _i: self._oeffnen())
        self.liste.currentItemChanged.connect(lambda *_: self._knoepfe())

    def _knoepfe(self) -> None:
        """Knöpfe freigeben."""
        gewaehlt = self.liste.currentItem() is not None
        self.oeffnen.setEnabled(gewaehlt)
        self.loeschen.setEnabled(gewaehlt)
        self.alle.setEnabled(self.liste.count() > 0)

    def _loeschen(self) -> None:
        """Gewählte Fassung löschen."""
        it = self.liste.currentItem()
        if it is not None and fassungen_loeschen(self.fenster, (it.data(Qt.UserRole),), w.FRAGE_EINE.format(it.text())):
            self.aktualisieren()

    def _alle_loeschen(self) -> None:
        """Alle Fassungen löschen."""
        kopien = tuple(self.liste.item(i).data(Qt.UserRole) for i in range(self.liste.count()))
        if fassungen_loeschen(self.fenster, kopien, w.FRAGE_ALLE.format(len(kopien))):
            self.aktualisieren()

    def aktualisieren(self) -> None:
        """Liste der Fassungen füllen."""
        tab = self.fenster.current_tab()
        pfad = getattr(tab, "path", None)
        self.liste.clear()
        for f in sicherungsaktionen.fassungen(pfad):
            it = QListWidgetItem(f.beschriftung); it.setData(Qt.UserRole, f.pfad); self.liste.addItem(it)
        self.leer.setText(w.OHNE_FASSUNGEN if pfad else w.UNGESPEICHERT)
        self.leer.setVisible(self.liste.count() == 0)
        self._knoepfe()

    def showEvent(self, e) -> None:
        """Bereitet den Inhalt beim Anzeigen vor."""
        super().showEvent(e)
        self.aktualisieren()

    def _oeffnen(self) -> None:
        """Gewählte Fassung öffnen."""
        it = self.liste.currentItem()
        if it is not None:
            fassung_oeffnen(self.fenster, it.data(Qt.UserRole))
