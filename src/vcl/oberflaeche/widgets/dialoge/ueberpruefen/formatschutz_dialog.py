"""„Formatierungseinschränkungen“: welche Absatzvorlagen im geschützten Dokument zulässig sind.

    d = FormatschutzDialog(parent, vorlagen, zulaessig)     # ``zulaessig`` None: alle; if d.exec(): d.ergebnis() → Namen der zulässigen Vorlagen

Das Fenster ändert das Dokument nicht."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QDialog, QListWidget, QListWidgetItem, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_KURZ
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout, FormularGitter, PanelFaehig, spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from writer.funktionen.schutz import schutztexte as texte


def _liste(name: str) -> QListWidget:
    """Benannte Liste."""
    w = QListWidget(); w.setMinimumHeight(HOEHE_LISTE_KURZ); w.setAccessibleName(name)
    w.setSelectionMode(QAbstractItemView.ExtendedSelection)
    return w


class FormatschutzDialog(PanelFaehig, QDialog):
    """Dialog zum Beschränken der Formatvorlagen."""
    def __init__(self, parent=None, vorlagen: tuple = (), zulaessig: tuple[str, ...] | None = None):
        """Baut FormatschutzDialog auf."""
        super().__init__(parent)
        self.setWindowTitle(texte.VORLAGEN_TITEL)
        self.vorlagen = tuple(vorlagen)
        self.gesperrt = set() if zulaessig is None else {v.name for v in self.vorlagen if v.sperrbar and v.name not in zulaessig}
        v = spalte("panel", self)
        kopf = FormularGitter()
        self.einblenden = Auswahlfeld()
        for schluessel, text in texte.FILTER:
            self.einblenden.addItem(text, schluessel)
        self.einblenden.setCurrentIndex(self.einblenden.findData("alle"))
        kopf.zeile(texte.EINBLENDEN, self.einblenden)
        v.addLayout(kopf)
        v.addWidget(hinweis_label(texte.ZULAESSIG))
        self.offen = _liste(texte.ZULAESSIG)
        v.addWidget(self.offen, 1)
        halter = QWidget(); knoepfe = FlussLayout(); halter.setLayout(knoepfe)
        self.begrenzen = knopf("gross", texte.GRENZWERT, aktion=lambda: self._verschieben(self.offen, True))
        self.alle_begrenzen = knopf("gross", texte.ALLE_BEGRENZEN, aktion=lambda: self._alle(True))
        self.zulassen = knopf("gross", texte.ZULASSEN, aktion=lambda: self._verschieben(self.zu, False))
        self.alle_zulassen = knopf("gross", texte.ALLE_ZULASSEN, aktion=lambda: self._alle(False))
        for k in (self.begrenzen, self.alle_begrenzen, self.zulassen, self.alle_zulassen):
            knoepfe.addWidget(k)
        v.addWidget(halter)
        v.addWidget(hinweis_label(texte.GESPERRT))
        self.zu = _liste(texte.GESPERRT)
        v.addWidget(self.zu, 1)
        fussleiste(self, v)
        self.einblenden.currentIndexChanged.connect(lambda _i: self.fuellen())
        for w in (self.offen, self.zu):
            w.itemSelectionChanged.connect(self._zustand)
        self.offen.itemDoubleClicked.connect(lambda _i: self._verschieben(self.offen, True))
        self.zu.itemDoubleClicked.connect(lambda _i: self._verschieben(self.zu, False))
        self.fuellen()

    def _gezeigt(self) -> list:
        """Laut Filter gezeigte Vorlagen."""
        return texte.gefiltert(self.vorlagen, self.einblenden.currentData())

    def fuellen(self) -> None:
        """Beide Listen füllen."""
        self.offen.clear(); self.zu.clear()
        for vorlage in self._gezeigt():
            ziel = self.zu if vorlage.name in self.gesperrt else self.offen
            it = QListWidgetItem(vorlage.name); it.setData(Qt.UserRole, vorlage.sperrbar)
            ziel.addItem(it)
        self._zustand()

    def _verschieben(self, quelle: QListWidget, sperren: bool) -> None:
        """Gewählte Vorlagen sperren oder freigeben."""
        for it in quelle.selectedItems():
            if not sperren:
                self.gesperrt.discard(it.text())
            elif it.data(Qt.UserRole):
                self.gesperrt.add(it.text())
        self.fuellen()

    def _alle(self, sperren: bool) -> None:
        """Alle sperren oder freigeben."""
        namen = {v.name for v in self._gezeigt() if v.sperrbar}
        self.gesperrt = self.gesperrt | namen if sperren else self.gesperrt - namen
        self.fuellen()

    def _zustand(self) -> None:
        """Knöpfe freigeben."""
        self.begrenzen.setEnabled(any(i.data(Qt.UserRole) for i in self.offen.selectedItems()))
        self.zulassen.setEnabled(bool(self.zu.selectedItems()))
        self.alle_begrenzen.setEnabled(any(v.sperrbar and v.name not in self.gesperrt for v in self._gezeigt()))
        self.alle_zulassen.setEnabled(self.zu.count() > 0)

    def ergebnis(self) -> tuple[str, ...]:
        """Erlaubte Vorlagen."""
        return tuple(v.name for v in self.vorlagen if v.name not in self.gesperrt)
