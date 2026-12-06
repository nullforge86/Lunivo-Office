"""Die Aktionen der Seite „Bearbeitung einschränken“: Dialoge zeigen und den Dokumentschutz setzen oder beenden."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.ueberpruefen import FormatschutzDialog, KennwortDialog
from writer.funktionen.schutz import schutzsteuerung as zustand, schutztexte as texte

MELDUNG_MS = 5000


def melden(fenster, text: str) -> None:
    if text:
        fenster.statusBar().showMessage(text, MELDUNG_MS)


def formate_umschalten(fenster, kennung: int, an: bool) -> None:
    melden(fenster, zustand.formate_beschraenken(kennung, an, zustand.zustand(kennung).vorlagen or _alle_namen(kennung)))


def _alle_namen(kennung: int) -> tuple[str, ...]:
    return tuple(v.name for v in zustand.vorlagen(kennung))


def formate_einstellen(fenster, kennung: int) -> None:
    z = zustand.zustand(kennung)
    d = FormatschutzDialog(fenster, zustand.vorlagen(kennung), z.vorlagen if z.formate else None)
    if d.exec():
        melden(fenster, zustand.formate_beschraenken(kennung, True, d.ergebnis()))


def starten(fenster, kennung: int, art: str) -> None:
    d = KennwortDialog(fenster, neu=True)
    if d.exec():
        z = zustand.zustand(kennung)
        melden(fenster, zustand.starten(kennung, art, d.ergebnis(), z.formate, z.vorlagen))


def beenden(fenster, kennung: int) -> None:
    kennwort = ""
    if zustand.zustand(kennung).mit_kennwort:
        d = KennwortDialog(fenster, neu=False)
        if not d.exec():
            return
        kennwort = d.ergebnis()
    melden(fenster, zustand.beenden(kennung, kennwort) or texte.BEENDET)


def naechster_bereich(fenster, kennung: int) -> None:
    if not zustand.naechster_bereich(kennung):
        melden(fenster, texte.KEINE_BEREICHE)
