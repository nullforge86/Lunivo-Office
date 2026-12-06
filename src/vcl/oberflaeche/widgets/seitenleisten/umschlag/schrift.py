"""„Schriftart …“ für eine Anschrift: das vorhandene Schriftart-Fenster; das Ergebnis wird als Zeichenformat des Umschlags gemerkt."""
from __future__ import annotations

from vcl.oberflaeche.rendering import wordart as texteffekt
from vcl.oberflaeche.widgets.dialoge.formatierung import SchriftartDialog, zu_zeichen
from writer.funktionen.umschlag import UmschlagEingaben


def schrift_waehlen(eltern, fenster, eingaben: UmschlagEingaben, merker: dict, wer: str) -> None:
    """``wer``: „empfaenger“ oder „absender“. ``merker`` hält die Werte des Fensters für den nächsten Aufruf."""
    d = SchriftartDialog(eltern, merker.get(wer))
    d.setWindowTitle("Empfänger(adresse)" if wer == "empfaenger" else "Absenderadresse")
    if not d.exec():
        return
    werte = d.werte()
    if werte.pop("als_standard", False):                      # „Standard …“: Schrift und Größe für neue Dokumente merken
        if werte["schrift"]:
            fenster.settings.set("standard/schrift", werte["schrift"])
        if werte["groesse"]:
            fenster.settings.set("standard/groesse", werte["groesse"])
    merker[wer] = werte
    zeichen = zu_zeichen(werte)
    if "effekt" in werte:
        zeichen.update(texteffekt.zu_zeichen(werte["effekt"]))
    setattr(eingaben, wer + "_zeichen", tuple(zeichen.items()))
