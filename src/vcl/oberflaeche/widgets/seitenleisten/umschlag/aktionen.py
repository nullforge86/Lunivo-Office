"""Die Aktionen der Seitenleiste „Umschläge“: Drucken, zum Dokument hinzufügen, Optionen."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QMessageBox

from vcl.oberflaeche.drucken import umschlag_drucken
from writer.funktionen.umschlag import UmschlagEingaben, umschlagaktionen, umschlagwerte as w

from .optionen import UmschlagOptionenDialog

MELDUNG_MS = 5000
OHNE_EMPFAENGER = "Bitte zuerst die Anschrift des Empfängers eingeben."


def _bereit(fenster, e: UmschlagEingaben) -> bool:
    """Prüfen, ob Angaben vorhanden sind."""
    if umschlagaktionen.hat_inhalt(e):
        return True
    QMessageBox.information(fenster, w.TITEL, OHNE_EMPFAENGER)
    return False


def drucken(fenster, e: UmschlagEingaben) -> None:
    """Umschlag drucken."""
    if not _bereit(fenster, e):
        return
    nummer = umschlagaktionen.druckausgabe(e)
    ergebnis = umschlag_drucken(fenster, nummer, w.ZUFUHR[e.zufuhr][1], w.EINZUG_BREITE_MM, e.oben_bedrucken, e.drucker, e.schacht)
    if ergebnis is not None:
        fenster.statusBar().showMessage("Umschlag gedruckt." if ergebnis else "Der Umschlag ließ sich nicht drucken.", MELDUNG_MS)


def hinzufuegen(fenster, e: UmschlagEingaben) -> None:
    """Umschlag zum Dokument hinzufügen."""
    t = fenster.current_tab()
    if t is None or not _bereit(fenster, e):
        return
    fertig = umschlagaktionen.zum_dokument_hinzufuegen(t.editor.kennung, e)
    fenster.statusBar().showMessage("Der Umschlag steht als erste Seite im Dokument." if fertig else "Dieses Dokument lässt sich nicht ändern.",
                                    MELDUNG_MS)
    t.editor.fokus_setzen()


def optionen(eltern, fenster, e: UmschlagEingaben, merker: dict) -> UmschlagEingaben:
    """Zeigt „Umschlagoptionen“. → die neuen Eingaben, bei „Abbrechen“ die bisherigen."""
    d = UmschlagOptionenDialog(eltern, fenster, e, merker)
    if d.exec() != QDialog.Accepted:
        return e
    neu = d.ergebnis()
    merker.update(d.merker)
    return neu
