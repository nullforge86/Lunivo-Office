"""Befehle des Markups: Filter (Kommentare, Einfügungen, Bearbeiter, Zeiten), Zustände der Klappen und das Entscheiden über angezeigte Änderungen.

Für das Dokument mit der Kennung; der Filter ist Zustand der Anzeige im Framework, die Fassungen (Bearbeiter, Zeiten) kommen aus dem Kern."""
from __future__ import annotations

from core.aenderungsverfolgung import vergleich as fassungen
from core.aenderungsverfolgung.vergleich import ist_gefiltert, ist_sichtbar
from framework.befehle.ausfuehrung import im_kontext_lesen, lesen
import framework.befehle.ueberpruefen.einstellungen as ueberpruefen_einstellungen
from framework.befehle.ueberpruefen.aenderungen import AenderungenBefehle
from framework.befehle.ueberpruefen.schutz import SCHUTZ_HINWEIS, ist_geschuetzt
from framework.befehle.ueberpruefen.typen import EntscheidenZustand, MarkupFilter
from framework.ereignisse import Melder
from framework.schnittstellen.datentypen import Art, Ereignis
from framework.schnittstellen.programm import Einstellungen
from framework.sitzungen import sitzung as _steuerung


class MarkupBefehle:
    """Befehle für Kommentare und nachverfolgte Änderungen: Anzeige, Filter, Ballons und Entscheiden."""
    def __init__(self, kennung: int, einstellungen: Einstellungen, melder: Melder):
        """Befehle für das Dokument anlegen."""
        self._kennung = kennung
        self._einstellungen = einstellungen
        self._melder = melder

    def _melden(self, text: str, dauer_ms: int = 4000) -> None:
        """Meldung für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": dauer_ms}))

    def _aenderungen(self) -> list:
        """Alle nachverfolgten Änderungen des Dokuments."""
        return im_kontext_lesen(self._kennung, lambda k: k.aenderungen()) or []

    # ---- Zustand ------------------------------------------------------------------------------------------------------------------
    def hat_kommentare(self) -> bool:
        """Wahr, wenn das Dokument Kommentare enthält."""
        return bool(im_kontext_lesen(self._kennung, lambda k: len(k.kommentar_bereiche())))

    def hat_aenderungen(self) -> bool:
        """Wahr, wenn nachverfolgte Änderungen vorliegen."""
        return bool(self._aenderungen())

    def kommentar_am_zeiger(self) -> bool:
        """Wahr, wenn an der Schreibmarke ein Kommentar liegt."""
        return im_kontext_lesen(self._kennung, lambda k: k.kommentar_am_zeiger()) is not None

    def markup_an(self) -> bool:
        """Wahr, wenn die Markierungen angezeigt werden."""
        return _steuerung.markup_an(self._kennung)

    # ---- Filter -------------------------------------------------------------------------------------------------------------------
    def filter(self) -> MarkupFilter:
        """Aktueller Anzeigefilter der Markierungen."""
        f = _steuerung.markup_filter(self._kennung)
        b = f["bearbeiter"]
        return MarkupFilter(bool(f["kommentare"]), bool(f["einfuegungen"]), None if b is None else frozenset(b), f["zeit"])

    def filter_setzen(self, **werte) -> None:
        """Anzeigefilter ändern."""
        _steuerung.markup_filter_setzen(self._kennung, **werte)

    def bearbeiter_namen(self) -> tuple[str, ...]:
        """Namen der Bearbeiter, die Änderungen gemacht haben."""
        return tuple(lesen(self._kennung, lambda s: fassungen.bearbeiter(s.dokument)) or ())

    def zeiten(self) -> tuple[str, ...]:
        """Tage, an denen Änderungen gemacht wurden."""
        return tuple(lesen(self._kennung, lambda s: fassungen.zeiten(s.dokument)) or ())

    def bearbeiter_umschalten(self, name: str) -> None:
        """Anzeige der Änderungen eines Bearbeiters ein- oder ausschalten."""
        alle = self.bearbeiter_namen()
        gewaehlt = _steuerung.markup_filter(self._kennung)["bearbeiter"]
        jetzt = set(alle if gewaehlt is None else gewaehlt)
        jetzt ^= {name}
        self.filter_setzen(bearbeiter=None if jetzt >= set(alle) else jetzt)

    def ballons(self) -> str:
        """Art der Ballonanzeige."""
        return ueberpruefen_einstellungen.ballons(self._einstellungen)

    def ballons_setzen(self, wert: str) -> None:
        """Art der Ballonanzeige setzen."""
        ueberpruefen_einstellungen.ballons_setzen(self._einstellungen, wert)

    # ---- Annehmen und Ablehnen --------------------------------------------------------------------------------------------------
    def entscheiden_zustand(self, schutz: str | None) -> EntscheidenZustand:
        """Zustand der Annehmen- und Ablehnen-Knöpfe laut Schutz und Änderungen."""
        alle = self._aenderungen()
        frei = bool(alle) and schutz is None
        f = _steuerung.markup_filter(self._kennung)
        gezeigt = frei and ist_gefiltert(f) and any(ist_sichtbar(b, f) for b in alle)
        am_zeiger = im_kontext_lesen(self._kennung, lambda k: k.aenderung_am_zeiger()) is not None
        return EntscheidenZustand(frei and am_zeiger, bool(gezeigt), frei)

    def angezeigte_entscheiden(self, annehmen: bool, schutz: str | None) -> None:
        """Alle angezeigten Änderungen annehmen oder ablehnen."""
        if ist_geschuetzt(schutz, "aenderungen", "lesen", "kommentare"):
            self._melden(SCHUTZ_HINWEIS)
            return
        f = _steuerung.markup_filter(self._kennung)
        einzeln = AenderungenBefehle(self._kennung, self._melder)
        n = 0
        for b in reversed(self._aenderungen()):                     # von hinten, damit die Stellen davor gültig bleiben
            if ist_sichtbar(b, f):
                einzeln.entscheiden(b["von"], b["bis"], annehmen)
                n += 1
        self._melden(f"{n} angezeigte Änderungen {'angenommen' if annehmen else 'abgelehnt'}.")
