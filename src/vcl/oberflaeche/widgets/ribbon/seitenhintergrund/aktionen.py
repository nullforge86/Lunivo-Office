"""Aktionen für den Seitenhintergrund: Seitenfarbe, Wasserzeichen, Seitenrahmen, Gitternetzlinien."""
from __future__ import annotations

from writer.werkzeugleisten.seitenhintergrund import UNVERAENDERT, abschnitt_wasserzeichen
from vcl.oberflaeche.widgets.dialoge.einfuegen import WasserzeichenDialog


class SeitenhintergrundAktionen:
    """Bedienaktionen des Reiters „Seitenhintergrund“."""
    def _seite_aendern(self, **felder):
        """Seiteneigenschaften ändern."""
        e = self.ed
        if not e:
            return
        pg = e.abschnitt_seite()
        for k, v in felder.items():
            setattr(pg, k, v)
        e.seiteneinrichtung_geaendert(pg)

    def seitenfarbe(self, k=None):
        """Bedienaktion »seitenfarbe«."""
        m = self.menue_seitenfarbe()
        self._popup(m)

    def wasserzeichen(self, k=None):
        """Bedienaktion »wasserzeichen«."""
        if not self.ed:
            return
        e = self.ed
        d = WasserzeichenDialog(self.w, e.abschnitt_seite().watermark or e.page.watermark, e.abschnitt_seite(),
                                str(self.w.settings.get("last_dir", "") or ""))
        if d.exec():
            self._wasserzeichen_setzen(d.ergebnis(), d.bereich())

    def _wasserzeichen_setzen(self, w: dict | None, bereich: str = "dokument") -> None:
        """Wasserzeichen für das ganze Dokument oder nur den Abschnitt mit der Schreibmarke („Übernehmen für“)."""
        e = self.ed
        if not e:
            return
        nr = e.abschnitt_nr()
        alt = e.page.watermark
        w = {k: v for k, v in (w or {}).items() if k != "abschnitt"} or None
        for i in range(1, e.abschnitte_anzahl()):
            ps = e.abschnitt_seite(i)
            neu = abschnitt_wasserzeichen(ps, i, nr, bereich, w, alt)
            if neu is not UNVERAENDERT:
                ps.watermark = neu
                e.abschnitt_seite_setzen(i, ps)
        if bereich == "dokument" or nr == 0:
            pg = e.page.copy(); pg.watermark = w
            e.seite_anwenden(pg)
        e.geaendert_setzen(True)
        e.ansicht.update()

    def seitenrahmen(self, k=None):
        """Bedienaktion »seitenrahmen«."""
        if not self.ed:
            return
        self.absatzRahmen(seite="seitenrand")                       # dasselbe Fenster, Reiter Seitenrand

    def netzlinien(self, k=None):
        """Bedienaktion »netzlinien«."""
        if self.ed:
            self.ed.gitter_setzen(not self.ed.gitter)
