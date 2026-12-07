"""Modell liste: aus ``vcl.oberflaeche.widgets.dialoge.ki.ki_modelle_dialoge`` herausgelöst."""
from __future__ import annotations
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem, QMessageBox, QWidget
from writer.funktionen import ki as KD
from vcl.oberflaeche.widgets.bausteine.zustaende import zeige_unter
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.felder import ListenLeiste
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_ANBIETER, HOEHE_LISTE_MITTEL, RAND_KEIN
from vcl.oberflaeche.widgets.dialoge.ki.ki_modelle_dialoge_hilfen import AnbieterDialog


def _tags_text(a) -> str:
    """Verwendungszwecke als Text."""
    n = dict(KD.anbieter_tags())
    return ", ".join(n[t] for t in a.verwendungFuer if t in n)


class ModellListe(QWidget):
    """Die Liste der verbundenen KI-Modelle: hinzufügen, bearbeiten, entfernen (im Fenster „KI-Einstellungen“ und als eigenes Fenster)."""

    def __init__(self, fenster, konfig):
        """Baut ModellListe auf."""
        super().__init__()
        self.fenster, self.k = fenster, konfig
        self.setMinimumHeight(HOEHE_LISTE_ANBIETER)
        g = FormularGitter(self)
        g.setContentsMargins(*RAND_KEIN)
        self.leiste = ListenLeiste("Anbieter hinzufügen", HOEHE_LISTE_MITTEL)
        self.liste, self.neu, self.bearb, self.weg = self.leiste.liste, self.leiste.neu, self.leiste.bearb, self.leiste.weg
        g.breit(self.leiste)
        self.leiste.neu_angefordert.connect(self._neu)
        self.leiste.bearbeiten_angefordert.connect(self._bearbeiten)
        self.leiste.entfernen_angefordert.connect(self._entfernen)
        self._fuellen()

    def _fuellen(self) -> None:
        """Anbieter auflisten."""
        self.liste.clear()
        for a in self.k.anbieter():
            teile = [a.modell, _tags_text(a), "Lokaler Anbieter" if KD.ist_lokale_url(a.url) else "Über das Internet"]
            it = QListWidgetItem(f"{a.name}\n{' · '.join(t for t in teile if t)}")
            it.setData(Qt.UserRole, a.id)
            self.liste.addItem(it)
        if self.liste.count():
            self.liste.setCurrentRow(0)                    # der erste Eintrag ist gewählt: ✎ und 🗑 sind sofort bedienbar
        self.leiste.knoepfe_pruefen()

    def _aktuell(self):
        """Gewählter Anbieter."""
        it = self.liste.currentItem()
        return self.k.anbieter_holen(it.data(Qt.UserRole)) if it else None

    def _neu(self) -> None:
        """Anbieter hinzufügen."""
        zeige_unter(self, AnbieterDialog(self.fenster, self.k), self._fuellen)

    def _bearbeiten(self) -> None:
        """Anbieter bearbeiten."""
        a = self._aktuell()
        if a:
            zeige_unter(self, AnbieterDialog(self.fenster, self.k, a), self._fuellen)

    def _entfernen(self) -> None:
        """Anbieter entfernen."""
        a = self._aktuell()
        if a and QMessageBox.question(self, "Entfernen", f"„{a.name}“ aus der Liste entfernen?") == QMessageBox.Yes:
            self.k.anbieter_entfernen(a.id)
            self._fuellen()
