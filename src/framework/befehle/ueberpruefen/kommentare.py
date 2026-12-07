"""Befehle der Kommentare: durchgehen, am Zeiger löschen, alle löschen – für das Dokument mit der Kennung, über den Änderungsrahmen.
Meldungen gehen als Ereignis an den Melder der Oberfläche."""
from __future__ import annotations

from framework.befehle.ausfuehrung import ausfuehren, im_kontext_bewegen, im_kontext_lesen, lesen
from framework.befehle.ueberpruefen.schutz import SCHUTZ_HINWEIS, ist_geschuetzt
from framework.ereignisse import Melder
from framework.schnittstellen.datentypen import Art, Ereignis


class KommentareBefehle:
    """Befehle für Kommentare: Springen und Löschen."""
    def __init__(self, kennung: int, melder: Melder):
        """Befehle für das Dokument anlegen."""
        self._kennung = kennung
        self._melder = melder

    def _melden(self, text: str, dauer_ms: int = 4000) -> None:
        """Meldung für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": dauer_ms}))

    def neu_erlaubt(self, schutz: str | None) -> bool:
        """Ein neuer Kommentar ist nur ohne Schreibschutz erlaubt; sonst Hinweis in der Statusleiste."""
        if ist_geschuetzt(schutz, "lesen"):
            self._melden(SCHUTZ_HINWEIS)
            return False
        return True

    def springen(self, delta: int) -> None:
        """Zum nächsten oder vorigen Kommentar springen."""
        im_kontext_bewegen(self._kennung, lambda k: int(k.springe(k.kommentar_bereiche(), delta) is not None))

    def am_zeiger_loeschen(self) -> None:
        """Kommentar an der Schreibmarke löschen."""
        kid = im_kontext_lesen(self._kennung, lambda k: k.kommentar_am_zeiger())
        if kid is not None:
            ausfuehren(self._kennung, lambda s: s.kommentar_loeschen(kid))
        else:
            self._melden("Der Zeiger steht in keinem Kommentar.")

    def vorhanden(self) -> bool:
        """Wahr, wenn das Dokument Kommentare enthält."""
        return bool(lesen(self._kennung, lambda s: len(s.dokument.kommentare)))

    def alle_loeschen(self) -> None:
        """Alle Kommentare löschen."""
        ausfuehren(self._kennung, lambda s: s.kommentar_loeschen(None))
