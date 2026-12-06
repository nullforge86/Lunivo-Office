"""Tabelleneigenschaften ▸ Reiter „Alternativtext“: Titel und Beschreibung der Tabelle."""
from __future__ import annotations

from PySide6.QtWidgets import QLabel, QPlainTextEdit, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel

_ERKLAERUNG = ("Titel und Beschreibungen bieten alternative, textbasierte Darstellungen der in Tabellen, Diagrammen, Bildern und anderen "
               "Objekten enthaltenen Informationen.")


class AlternativtextSeite(QWidget):
    def __init__(self, stand):
        super().__init__()
        g = FormularGitter(self)
        g.breit(abschnittstitel("Titel"))
        self.titel = zeilenfeld("standard", stand.alt_titel, platzhalter="Inhalt eingeben", name="Titel")
        g.breit(self.titel)
        g.breit(abschnittstitel("Beschreibung"))
        self.text = QPlainTextEdit(stand.alt_text); self.text.setPlaceholderText("Inhalt eingeben"); self.text.setAccessibleName("Beschreibung")
        self.text.setTabChangesFocus(True)
        g.breit(self.text)
        erklaerung = QLabel(_ERKLAERUNG); erklaerung.setWordWrap(True)
        g.breit(erklaerung)

    def werte(self) -> dict:
        return {"alt_titel": self.titel.text(), "alt_text": self.text.toPlainText()}
