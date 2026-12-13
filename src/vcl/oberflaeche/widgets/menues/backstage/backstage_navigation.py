"""Navigation und Öffnen/Schließen der Backstage-Dateiansicht."""
from __future__ import annotations

from PySide6.QtCore import QSize
from vcl.oberflaeche.widgets.menues.dropdown import MenueTafel
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL, PADDING_BACKSTAGE_STEUERKNOPF

from .backstage_start_rahmen import startrahmen


class BackstageNavigationBaustein:
    """Baustein für die Navigation der Backstage-Dateiansicht."""

    def _backstage_verbinden(self):
        """Reiterleiste mit der Dateiansicht verbinden."""
        r = getattr(self.band, "reiter", None)
        if r is None:
            return
        self.backstage.hide()
        self.arbeit.show()
        r.currentChanged.connect(self._reiter_gewechselt)
        r.tabBarClicked.connect(self._reiter_angeklickt)
        # Die Datei-Ansicht heißt „☰ Menü“ und steht ganz links vor dem Schnellzugriff; der Reiter „Datei“ bleibt dafür verborgen
        for i in range(r.count()):
            if r.tabText(i) == "Datei":
                r.setTabVisible(i, False)
        k = self.band.menue_knopf
        try:
            k.clicked.disconnect()
        except (RuntimeError, TypeError):
            pass
        k.setText("Menü"); k.setIcon(symbole.symbolbild("menu", ICON_NORMAL)); k.setIconSize(QSize(ICON_NORMAL, ICON_NORMAL)); k.setCheckable(True); k.setToolTip("Menü: Neu, Öffnen, Speichern, Exportieren, Drucken, Optionen, Hilfe")
        k.setProperty("rolle", "steuerknopf")          # die Farbe des geöffneten Menüs kommt aus dem Thema (thema.py)
        k.clicked.connect(self._menue_geklickt)
        r.currentChanged.connect(lambda i, kk=k: kk.setChecked(self._ist_datei(i)))


    def _menue_geklickt(self):
        """☰ Menü: öffnet die Datei-Ansicht, ein zweiter Klick schließt sie wieder."""
        r = self.band.reiter
        if self.backstage.isVisible():
            self.backstage_schliessen()
            return
        i = next((n for n in range(r.count()) if r.tabText(n) == "Datei"), None)
        if i is not None:
            r.setCurrentIndex(i)
        self.band.menue_knopf.setChecked(self.backstage.isVisible())


    def _ist_datei(self, i: int) -> bool:
        """Wahr beim Reiter „Datei“."""
        r = self.band.reiter
        return 0 <= i < r.count() and r.tabText(i) == "Datei"


    def _reiter_gewechselt(self, i: int):
        """Beim Reiterwechsel Dateiansicht öffnen oder schließen."""
        if self._ist_datei(i):
            self.backstage_oeffnen()
        else:
            self._letzter_reiter = i
            self.backstage_zu()


    def _reiter_angeklickt(self, i: int):
        """Erneuten Klick auf „Datei“ behandeln."""
        import time
        if self._ist_datei(i) and self.backstage.isVisible() and time.monotonic() - self._bs_zeit > 0.4:   # zweiter Klick schließt
            self.backstage_schliessen()


    def backstage_oeffnen(self, seite: str = "zuletzt", unter: str | None = None):
        """Dateiansicht öffnen."""
        import time
        self._bs_zeit = time.monotonic()
        self.band.stapel.hide()
        self.band.linie.hide()
        if getattr(self.band, "schnell_unten", None) is not None:      # Schnellzugriff unter dem Band geht mit dem Band
            self.band.schnell_unten.hide()
        self.arbeit.hide()
        self.backstage.oeffnen(seite, unter)
        self.backstage.show()
        if hasattr(self.band, "menue_knopf"):
            self.band.menue_knopf.setChecked(True)


    def backstage_zu(self):
        """Dateiansicht ausblenden."""
        if not self.backstage.isVisible():
            return
        self.backstage.hide()
        self.arbeit.show()
        startrahmen(self, False)                                  # Menüband und Statusleiste kommen zurück
        if hasattr(self.band, "stapel") and not self.band._eingeklappt:
            self.band.stapel.show()
        if hasattr(self.band, "linie"):
            self.band.linie.show()
        if getattr(self.band, "schnell_unten", None) is not None:
            self.band.schnell_unten.show()
        if hasattr(self.band, "menue_knopf"):
            self.band.menue_knopf.setChecked(False)
        self.ki.geaendert.emit()                                   # Einstellungen der Optionen übernehmen (KI, Anbieter …)
        t = self.current_tab()
        if t is not None:
            t.editor.fokus_setzen()                                    # Arbeitskontext: weiterschreiben, wo man aufgehört hat


    def backstage_schliessen(self):
        """Dateiansicht verlassen."""
        r = self.band.reiter
        if self._ist_datei(r.currentIndex()):
            r.setCurrentIndex(self._letzter_reiter if not self._ist_datei(self._letzter_reiter) else 1)
        self.backstage_zu()


    def show_main_menu(self):
        """Hauptmenü anzeigen."""
        daten = next(m for m in self.band.daten["menues"] if m["name"] == "Datei")
        self._tafel = MenueTafel(daten["punkte"], self.befehle, self)
        self._tafel.zeigen_unter(self.band.menue_knopf)
