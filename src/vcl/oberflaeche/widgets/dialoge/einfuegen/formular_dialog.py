"""Dialog zum Anlegen eines Formularfelds (Textfeld, Auswahlliste, Datum, Kontrollkästchen, Schaltfläche)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtWidgets import QComboBox, QDialog, QLabel, QLineEdit, QPlainTextEdit

from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
import vcl.oberflaeche.rendering.textfelder as FO
from vcl.oberflaeche.rendering.textfelder import Feldbeschreibung
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_TEXT_NORMAL
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

TITEL = {"text": "Textfeld", "auswahl": "Auswahlliste", "datum": "Datumsfeld", "kasten": "Kontrollkästchen", "knopf": "Schaltfläche"}


from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from writer.funktionen.objekte import formular_aktionen
class FormFeldDialog(PanelFaehig, QDialog):
    """Dialog für ein Formularfeld."""
    def __init__(self, fenster, art: str, bestehend: Feldbeschreibung | None = None):
        """Baut FormFeldDialog auf."""
        super().__init__(fenster)
        self.art = art
        m = bestehend or Feldbeschreibung(art)
        self.setWindowTitle(TITEL[art] + " einfügen" if not bestehend else TITEL[art] + " bearbeiten")
        f = FormularGitter()
        self.name = zeilenfeld("frei", m.name)
        self.name.setPlaceholderText("z. B. Vorname")
        f.zeile("Name des Feldes", self.name)
        self.platz = zeilenfeld("frei", m.platzhalter)
        self.beschriftung = zeilenfeld("frei", m.beschriftung)
        self.liste = QPlainTextEdit("\n".join(m.optionen))
        self.aufschrift = zeilenfeld("frei", m.aufschrift or "Absenden")
        self.aktion = Auswahlfeld(); self.aktion.addItems(formular_aktionen()); self.aktion.setCurrentText(m.aktion or "Keine")
        if art in ("text", "auswahl", "datum"):
            self.platz.setPlaceholderText({"text": "Text eingeben", "auswahl": "Auswahl treffen", "datum": "Datum wählen"}[art])
            f.zeile("Hinweis im leeren Feld", self.platz)
        if art == "auswahl":
            self.liste.setPlaceholderText("Ein Eintrag pro Zeile")
            self.liste.setFixedHeight(HOEHE_TEXT_NORMAL)
            f.zeile("Einträge", self.liste)
        if art == "kasten":
            f.zeile("Beschriftung daneben", self.beschriftung)
        if art == "knopf":
            f.zeile("Aufschrift", self.aufschrift)
            f.zeile("Aktion beim Klicken", self.aktion)
        v = _spalte("standard", self)
        v.addLayout(f)
        info = QLabel("Felder werden in DOCX als Inhaltssteuerelemente gespeichert und lassen sich auch in anderen Textprogrammen ausfüllen.")
        info.setWordWrap(True)
        hinweis_stil(info)
        v.addWidget(info)
        v.addWidget(knopfzeile(self, bei_ok=self._ok))

    def _ok(self) -> None:
        """Eingaben prüfen und übernehmen."""
        if self.art == "auswahl" and not [z for z in self.liste.toPlainText().splitlines() if z.strip()]:
            self.liste.setFocus()
            return
        self.accept()

    def meta(self) -> Feldbeschreibung:
        """Beschreibung des Formularfelds."""
        if self.art == "auswahl":
            return FO.meta("auswahl", self.name.text().strip(), platzhalter=self.platz.text().strip(),
                           optionen=tuple(z.strip() for z in self.liste.toPlainText().splitlines() if z.strip()))
        if self.art == "kasten":
            return FO.meta("kasten", self.name.text().strip(), beschriftung=self.beschriftung.text().strip())
        if self.art == "knopf":
            return FO.meta("knopf", self.name.text().strip(), aufschrift=self.aufschrift.text().strip() or "Schaltfläche",
                           aktion=self.aktion.currentText())
        return FO.meta(self.art, self.name.text().strip(), platzhalter=self.platz.text().strip())
