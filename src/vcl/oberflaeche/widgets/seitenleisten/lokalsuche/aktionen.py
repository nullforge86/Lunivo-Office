"""Die Aktionen der Suche „In Dateien“: suchen (im Hintergrund) und eine Fundstelle öffnen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.ki import HintergrundLauf
from writer.funktionen.lokalsuche import suchaktionen


def starten(fenster, pool, sender, frage: str, felder) -> str:
    """Die Suche im Hintergrund anstoßen (``felder``: die Filter). Gesucht wird im gewählten Ordner, ohne Wahl in den freigegebenen.
    → leer, wenn sie läuft, sonst der Grund, warum nicht."""
    freigegeben = tuple(fenster.ki.konfig.dokumentsuche_optionen().ordner)
    gesucht = (felder.ordner,) if felder.ordner else freigegeben
    filter_ = felder.wert()
    grund = suchaktionen.einwand(frage, gesucht, filter_)
    if grund:
        return grund
    index_ordner = tuple(dict.fromkeys(freigegeben + gesucht))
    pfad = fenster.ki.konfig.dokumentindex_pfad()
    pool.start(HintergrundLauf(sender, lambda: {"treffer": suchaktionen.suchen(pfad, frage, index_ordner, gesucht, filter_)}))
    return ""


def fundstelle_oeffnen(fenster, pfad: str) -> None:
    """Gefundene Datei öffnen."""
    if pfad:
        fenster.open_path(pfad)
