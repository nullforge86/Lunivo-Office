"""Die vier Haken im Reiter „Kopf- und Fußzeile“: zwei Spalten zu je zwei Zeilen. Nur Darstellung; Werte und Änderungen gehen ans Framework.

Die Verknüpfungs-Haken sind grau, solange es keinen vorherigen Abschnitt gibt."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtWidgets import QWidget

from writer.funktionen.kopffuss import bandhaken as B
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe, spalte


class _Haken(QWidget):
    """Block der Kopf- und Fußzeilenoptionen."""
    auffrischen = None

    def showEvent(self, ev):                       # beim Einblenden den Stand des Abschnitts holen
        """Bereitet den Inhalt beim Anzeigen vor."""
        if self.auffrischen:
            self.auffrischen()
        super().showEvent(ev)


def haken_block(befehle: Callable) -> QWidget:
    """``befehle`` liefert die Befehle des Frameworks für das aktuelle Dokument (``None`` ohne Dokument)."""
    host = _Haken()
    zeile = reihe("inhalt", host)
    kaestchen: dict = {}

    def laden() -> None:
        """Häkchen an den Stand angleichen."""
        fw = befehle()
        stand = {}
        if fw is not None:
            moeglich = fw.verknuepfung_moeglich()
            stand = {B.ERSTE_SEITE: (fw.erste_seite_anders(), True), B.GERADE_UNGERADE: (fw.gerade_ungerade(), True),
                     B.KOPF: (fw.verknuepft(B.KOPF), moeglich), B.FUSS: (fw.verknuepft(B.FUSS), moeglich)}
        for schluessel, k in kaestchen.items():
            an, frei = stand.get(schluessel, (False, False))
            k.blockSignals(True)
            k.setChecked(an)
            k.setEnabled(frei)
            k.blockSignals(False)

    def umschalten(schluessel: str, an: bool) -> None:
        """Option umschalten."""
        fw = befehle()
        if fw is None:
            return
        if schluessel == B.ERSTE_SEITE:
            fw.optionen_setzen(an, fw.gerade_ungerade())
        elif schluessel == B.GERADE_UNGERADE:
            fw.optionen_setzen(fw.erste_seite_anders(), an)
        elif an != fw.verknuepft(schluessel):
            fw.verknuepfung_umschalten(schluessel)
        laden()

    for eintraege in (B.SEITEN, B.VERKNUEPFT):
        s = spalte("eng")
        for schluessel, text in eintraege:
            kaestchen[schluessel] = haken("standard", text, aktion=lambda an, w=schluessel: umschalten(w, an))
            s.addWidget(kaestchen[schluessel])
        s.addStretch(1)
        zeile.addLayout(s)
    laden()
    host.auffrischen = laden
    return host
