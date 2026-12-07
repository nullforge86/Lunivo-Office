"""Das Sicherungskennwort des Dokumentschutzes: beim Starten neu vergeben (zweimal, freiwillig), beim Beenden eingeben.

    d = KennwortDialog(parent, neu=True)            # if d.exec(): d.ergebnis() → Kennwort (leer: ohne Kennwort)"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.rahmen import DialogRahmen
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from writer.funktionen.schutz import schutztexte as texte


class KennwortDialog(DialogRahmen):
    """Dialog zur Kennworteingabe."""
    def __init__(self, parent=None, neu: bool = True):
        """Baut KennwortDialog auf."""
        super().__init__(parent, texte.KENNWORT_TITEL)
        self.neu = neu
        self.kennwort = zeilenfeld("gross", passwort=True, name=texte.KENNWORT_NEU if neu else texte.KENNWORT_EINGEBEN)
        self.zeile(texte.KENNWORT_NEU if neu else texte.KENNWORT_EINGEBEN, self.kennwort)
        self.nochmal = None
        if neu:
            self.nochmal = zeilenfeld("gross", passwort=True, name=texte.KENNWORT_NOCHMAL)
            self.zeile(texte.KENNWORT_NOCHMAL, self.nochmal)
        self.hinweis = hinweis_label(texte.KENNWORT_HINWEIS if neu else "")
        self.layout().insertWidget(1, self.hinweis)

    def accept(self) -> None:
        """Wiederholung prüfen und übernehmen."""
        if self.nochmal is not None and self.nochmal.text() != self.kennwort.text():
            self.hinweis.setText(texte.KENNWORT_UNGLEICH)
            return
        super().accept()

    def ergebnis(self) -> str:
        """Eingegebenes Kennwort."""
        return self.kennwort.text()
