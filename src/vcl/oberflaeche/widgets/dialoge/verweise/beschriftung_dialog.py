"""Dialog „Beschriftung“ wie die Vorlage: Feld mit „Tabelle 1“ zum Weiterschreiben, Bezeichnung, Position (nur bei markiertem Objekt), „Bezeichnung nicht in der
Beschriftung verwenden“, Neues Etikett / Bezeichnung löschen / Nummerierung.

    d = BeschriftungDialog(parent, eigene, naechste, objekt=True, label="Tabelle")     # if d.exec(): d.ergebnis(), d.eigene

``naechste(label, zahl)`` liefert die Nummer der neuen Beschriftung. ``ergebnis()`` → label, nach, oben, ohne, zahl; ``eigene`` ist die (geänderte) Liste
eigener Bezeichnungen, die der Aufrufer sich merkt."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from writer.anbindung import beschriftungs_bezeichnungen
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_MIN_ZEICHEN
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, UmbruchSchalter
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.verweise.dialog_hilfen import titel as _titel
from vcl.oberflaeche.widgets.dialoge.verweise.nummerierung_dialog import NummerierungDialog


class BeschriftungDialog(PanelFaehig, QDialog):
    """Dialog Beschriftung einfügen."""
    def __init__(self, parent=None, eigene: list[str] | None = None, naechste=None, objekt: bool = False, label: str = "Abbildung"):
        """Baut BeschriftungDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Beschriftung")
        self._naechste = naechste or (lambda _l, _z: "1")
        self.eigene = list(eigene or [])
        self.zahl = "arabisch"
        self._vorne = ""
        v = _spalte("standard", self)
        g = FormularGitter()                                                   # passt sich der Breite an (Seitenleiste), nichts abgeschnitten
        self.text = zeilenfeld("standard", name="Beschriftung")
        g.breit(_titel("&Beschriftung:", self.text)); g.breit(self.text)
        self.label = Auswahlfeld(); self.label.setAccessibleName("Bezeichnung")
        self.label.addItems(list(beschriftungs_bezeichnungen()) + [x for x in self.eigene if x not in beschriftungs_bezeichnungen()])
        self.label.setCurrentText(label)
        self.pos = Auswahlfeld(); self.pos.addItems(["Unter dem ausgewählten Element", "Über dem ausgewählten Element"])
        self.pos.setEnabled(objekt); self.pos.setAccessibleName("Position")
        self.pos.zeichen(DROPDOWN_MIN_ZEICHEN)
        g.zeile(_titel("B&ezeichnung:", self.label), self.label)
        g.zeile(_titel("&Position:", self.pos), self.pos)
        self.ohne = UmbruchSchalter("Be&zeichnung nicht in der Beschriftung verwenden"); g.breit(self.ohne)
        z = FlussLayout(8)
        self.neu = knopf("gross", "Neues &Etikett…", aktion=self._neu)
        self.loeschen = knopf("gross", "Bezeichnung &löschen", aktion=self._loeschen)
        self.nummerierung = knopf("gross", "N&ummerierung…", aktion=self._nummerierung)
        for k in (self.neu, self.loeschen, self.nummerierung):
            z.addWidget(k)
        g.breit(z)
        v.addLayout(g); v.addStretch(1)
        fussleiste(self, v)
        self.label.currentTextChanged.connect(lambda _t: self._vorspann())
        self.ohne.toggled.connect(lambda _a: self._vorspann())
        self._vorspann()

    def _vorspann(self) -> None:
        """Den Anfang „Tabelle 1“ im Feld erneuern, Geschriebenes dahinter behalten."""
        rest = self.text.text()[len(self._vorne):] if self.text.text().startswith(self._vorne) else ""
        nr = self._naechste(self.label.currentText(), self.zahl)
        self._vorne = nr if self.ohne.isChecked() else f"{self.label.currentText()} {nr}"
        self.text.setText(self._vorne + rest)
        self.loeschen.setEnabled(self.label.currentText() not in beschriftungs_bezeichnungen())

    def _neu(self) -> None:
        """Neue Bezeichnung anlegen."""
        t, ok = EingabeFenster.getText(self, "Neue Bezeichnung", "&Bezeichnung:")
        t = " ".join(t.split())
        if ok and t:
            if self.label.findText(t) < 0:
                self.label.addItem(t); self.eigene.append(t)
            self.label.setCurrentText(t)

    def _loeschen(self) -> None:
        """Eigene Bezeichnung löschen."""
        t = self.label.currentText()
        if t in self.eigene:
            self.eigene.remove(t)
            self.label.removeItem(self.label.currentIndex())

    def _nummerierung(self) -> None:
        """Nummerierungsdialog öffnen."""
        d = NummerierungDialog(self, self.zahl)
        if d.exec():
            self.zahl = d.zahl()
            self._vorspann()

    def ergebnis(self) -> dict:
        """Angaben der Beschriftung."""
        t = self.text.text()
        nach = t[len(self._vorne):] if t.startswith(self._vorne) else (": " + t.strip() if t.strip() else "")
        return {"label": self.label.currentText(), "nach": nach, "oben": self.pos.isEnabled() and self.pos.currentIndex() == 1,
                "ohne": self.ohne.isChecked(), "zahl": self.zahl}
