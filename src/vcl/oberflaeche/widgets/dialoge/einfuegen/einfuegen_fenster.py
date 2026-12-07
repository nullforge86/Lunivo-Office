"""Dialoge für Zahl und AutoText."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QLabel, QListWidget, QListWidgetItem
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from writer.anbindung import typen_aus_zahlformat, zahl_text
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.abstaende import EINFUEGEN_TYP_ZEILEN
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_SEITENLEISTE, ZUGABE_LISTE
from vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_fenster_hilfen import _titel


class ZahlDialog(PanelFaehig, QDialog):
    """Feld „Zahl“, darunter die Liste „Zahlentyp“ (wie die Vorlage „Zahl“)."""

    def __init__(self, parent=None):
        """Baut ZahlDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Zahl")
        v = _spalte("standard", self)
        self.zahl = zeilenfeld("standard", name="Zahl")
        v.addWidget(_titel("&Zahl", self.zahl)); v.addWidget(self.zahl)
        self.typ = QListWidget(); self.typ.setAccessibleName("Zahlentyp")
        for k, t in typen_aus_zahlformat():
            it = QListWidgetItem(t); it.setData(Qt.UserRole, k); self.typ.addItem(it)
        self.typ.setCurrentRow(0)
        self.typ.setMinimumHeight(self.typ.sizeHintForRow(0) * EINFUEGEN_TYP_ZEILEN + ZUGABE_LISTE)
        v.addWidget(_titel("Zahlen&typ", self.typ)); v.addWidget(self.typ)
        self.hinweis = QLabel(""); hinweis_stil(self.hinweis); self.hinweis.setWordWrap(True)
        v.addWidget(self.hinweis)
        self.ok = fussleiste(self, v, bei_ok=self._pruefen)
        self.typ.itemDoubleClicked.connect(lambda _i: self._pruefen())
        self.zahl.textChanged.connect(lambda _t: self.hinweis.setText(""))
        self.resize(BREITE_SEITENLEISTE, 0)

    def ergebnis(self) -> str:
        """Die Zahl im gewählten Typ; ``ValueError`` bei falscher Eingabe."""
        text = self.zahl.text().strip().replace(".", "")
        if not text.isdigit():
            raise ValueError("Bitte eine ganze Zahl eingeben.")
        return zahl_text(int(text), self.typ.currentItem().data(Qt.UserRole))

    def _pruefen(self) -> None:
        """Zahleneingabe prüfen."""
        try:
            self.ergebnis()
        except ValueError as e:
            self.hinweis.setText(str(e)); self.zahl.setFocus()
            return
        self.accept()


class AutoTextDialog(PanelFaehig, QDialog):
    """„AutoText erstellen“: Name für die Markierung (Vorschlag: ihre ersten Wörter)."""

    def __init__(self, parent=None, markierung: str = ""):
        """Baut AutoTextDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("AutoText erstellen")
        v = _spalte("standard", self)
        self.feld = zeilenfeld("gross", " ".join(markierung.split()[:4])[:40])
        t = _titel("Bitte geben Sie einen &Namen für den AutoText-Eintrag an:", self.feld); t.setWordWrap(True)
        v.addWidget(t); v.addWidget(self.feld); v.addStretch(1)
        self.ok = fussleiste(self, v)
        self.feld.textChanged.connect(lambda x: self.ok.setEnabled(bool(x.strip())))
        self.ok.setEnabled(bool(self.feld.text().strip()))

    def name(self) -> str:
        """Eingegebener Name."""
        return self.feld.text().strip()
