"""Aktionen des Zooms: größer, kleiner, normal, Seitenbreite, ganze Seite, Zoomstufe wählen. Der Zoomwert liegt im Editor, die Befehle im Farmwork."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.seite import ZoomDialog


class ZoomAktionen:
    """Bedienaktionen des Reiters „Ansicht“."""
    def groesser(self, k=None):
        """Bedienaktion »groesser«."""
        fw = self._ansicht()
        if fw is not None:
            fw.zoom_um(1.1)

    def kleiner(self, k=None):
        """Bedienaktion »kleiner«."""
        fw = self._ansicht()
        if fw is not None:
            fw.zoom_um(1 / 1.1)

    def normal(self, k=None):
        """Bedienaktion »normal«."""
        fw = self._ansicht()
        if fw is not None:
            fw.zoom_setzen(1.0)

    def zoomBreite(self, k=None):
        """Bedienaktion »zoom Breite«."""
        t = self.w.current_tab()
        if t:
            t.zoom_breite()

    def zoomText(self, k=None):
        """Bedienaktion »zoom Text«."""
        t = self.w.current_tab()
        if t:
            t.zoom_text()

    def zoomSeite(self, k=None):
        """Bedienaktion »zoom Seite«."""
        t = self.w.current_tab()
        if t:
            t.zoom_seite()

    def zoomStufe(self, k=None):
        """Bedienaktion »zoom Stufe«."""
        fw = self._ansicht()
        if fw is None:
            return
        d = ZoomDialog(self.w, fw.zoom())
        if d.exec():
            art, wert = d.ergebnis()
            if art == "breite":
                self.zoomBreite()
            elif art == "seite":
                self.zoomSeite()
            else:
                fw.zoom_setzen(wert)
