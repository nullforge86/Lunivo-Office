"""Seitenleiste, Teil Unterfunktionen: Zusatzbefehle ausführen und Unterfenster als Seiten zeigen und schließen."""
from __future__ import annotations

from PySide6.QtCore import QTimer

from vcl.oberflaeche.widgets.seitenleisten.bereiche import bereichstitel
from vcl.oberflaeche.widgets.seitenleisten.panel.zusatz_panel import ZusatzPanel, ausfuehren_in
from writer.funktionen.seitenbereiche import bereichszuordnung


class SchreibhilfeUnterfunktionen:
    """Fenster als Seiten der Seitenleiste — immer eines zur Zeit, und es steht vorn:

    - Ein Fenster, das aufgeht, steht sofort vorn, auch wenn man zwischendurch in einen anderen Bereich gewechselt hat.
    - Dieselbe Funktion noch einmal holt das offene Fenster nach vorn, statt es ein zweites Mal zu öffnen.
    - Eine andere Funktion aus Band, Menü, Kontextmenü oder Randleiste schließt das offene Fenster (wie „Abbrechen“) und öffnet sich danach:
      Ihr Befehl läuft noch einmal, sobald das alte Fenster ganz zu ist, so stapeln sich keine Warteschleifen.
    - Nur ein Unterfenster, das man im offenen Fenster selbst öffnet (zum Beispiel „Farben“ aus „Rahmen und Schattierung“), legt sich
      darüber, mit „← Zurück“.
    """
    def zusatz_ausfuehren(self, d) -> bool:
        """Ein Zusatzfenster als Seite hier in der Seitenleiste zeigen, solange man es bearbeitet (wie ``d.exec()``). Die Breite bleibt."""
        offen = getattr(self, "_zusatz", None)
        if offen is not None:
            return self._neben_offenem(offen, d)
        seite = ZusatzPanel(self._titel_eines_bereichs)
        seite.verfuegbar =max(300, self.width()) - 36                      # Seitenleiste ohne Ränder und Rollbalken
        seite.verfuegbar_hoehe = max(300, self.height() - 140)                      # ohne Kopf und Knopfzeile
        befehle = getattr(self.fenster, "befehle", None)
        seite.befehlstiefe = befehle.befehlstiefe() if hasattr(befehle, "befehlstiefe") else 0
        self._zusatz = seite
        self.stapel.addWidget(seite)
        vorher = self.__dict__.pop("_vorher_weiter", None) or (self.stapel.currentWidget(), self.isHidden())   # ersetzt es ein Fenster, gilt dessen Rückweg

        def zeigen() -> None:
            """Unterseite zeigen."""
            seite.setAccessibleName(d.windowTitle())                # der Titel steht sofort fest: die Randleiste zeigt ihn am Knopf der Unterfunktion
            self._vorn(seite)
            if getattr(self.fenster, "zusatz_seite", None) is not None:
                self.fenster.zusatz_seite = "rechts"                # „links“ gilt nur fürs Öffnen: was danach aus Band oder Menü kommt, öffnet sich wieder rechts

        def zurueck() -> None:
            """Fenster zu: zur vorigen Seite zurückkehren — aber nur, wenn das Fenster vorn stand (sonst bleibt man, wo man gerade ist)."""
            vorn = self.stapel.currentWidget() is seite
            ersetzt = "_danach" in self.__dict__                    # ein anderes Fenster kommt gleich an seine Stelle
            if vorn:
                self._seite_wieder(vorher[0])
            self.stapel.removeWidget(seite); seite.deleteLater()
            self._zusatz = None
            if ersetzt:
                self._vorher_weiter = vorher                        # das nächste Fenster übernimmt den Rückweg
            elif vorn and vorher[1]:
                self.hide()
            self.bereich_geaendert.emit(self.stapel.currentIndex())
            t = self.fenster.current_tab() if hasattr(self.fenster, "current_tab") else None
            if vorn and not ersetzt and t is not None:
                t.editor.fokus_setzen()                                 # Fenster zu: weiterschreiben, wo man war
        ok = ausfuehren_in(seite, d, zeigen, zurueck)
        danach = self.__dict__.pop("_danach", None)
        if danach is not None:                                          # erst jetzt ist das alte Fenster ganz zu, auch seine Warteschleife
            weiter = self.__dict__.pop("_vorher_weiter", None)
            QTimer.singleShot(0, lambda: self._weiter_mit(danach, weiter))
        return ok

    def _neben_offenem(self, offen: ZusatzPanel, d) -> bool:
        """Es ist schon ein Fenster offen: ``d`` als Unterfenster darüberlegen, das gleiche offene nach vorn holen oder das offene ersetzen."""
        befehle = getattr(self.fenster, "befehle", None)
        befehl = befehle.laufender_befehl(offen.befehlstiefe) if hasattr(befehle, "laufender_befehl") else None
        elter = d.parentWidget()
        von_hier = elter is not None and (elter is self or self.isAncestorOf(elter)) and not offen.enthaelt(elter)   # von einer anderen Seite dieser Leiste (Suchen ▸ Format …)
        if offen.enthaelt(elter) or (befehl is None and not von_hier):  # aus dem offenen Fenster heraus geöffnet: ein Unterfenster
            self._vorn(offen)
            return offen.unter_ausfuehren(d)
        if offen.hat_fenster_wie(d):                                    # dieselbe Funktion ist schon offen: nur nach vorn holen
            d.setParent(None)
            self._vorn(offen)
        elif befehl is None:                                            # ohne Befehl, von einer anderen Seite: das offene schließen, dieses gleich hier zeigen
            offen.alle_schliessen()
            if getattr(self, "_zusatz", None) is offen:                 # es ließ sich nicht schließen: dann darüberlegen
                self._vorn(offen)
                return offen.unter_ausfuehren(d)
            return self.zusatz_ausfuehren(d)
        else:                                                           # eine andere Funktion: das offene schließen, dann ihren Befehl noch einmal
            d.setParent(None)                                           # dieses Fenster wird nicht gebraucht
            seite = getattr(self.fenster, "zusatz_seite", None)
            self.zusatz_ersetzen(lambda: self._nochmal(befehle, befehl, seite))
        return False

    def _nochmal(self, befehle, befehl: tuple, seite: str | None) -> None:
        """Einen Befehl nach dem Ersetzen noch einmal ausführen, in derselben Seitenleiste wie beim Klick (``seite``: „links“ oder „rechts“)."""
        if seite is not None:
            self.fenster.zusatz_seite = seite
        try:
            befehle.tun(*befehl)
        finally:
            if seite is not None:
                self.fenster.zusatz_seite = "rechts"

    def _vorn(self, seite) -> None:
        """``seite`` vorn zeigen, die Seitenleiste notfalls öffnen."""
        if self.isHidden():
            self.show()
        self.stapel.setCurrentWidget(seite)
        self.bereich_geaendert.emit(self.stapel.currentIndex())

    def _seite_wieder(self, w) -> None:
        """Die Seite ``w`` wieder vorn zeigen; gibt es sie nicht mehr, die Schreibhilfe."""
        for i in range(self.stapel.count()):
            if self.stapel.widget(i) is w:
                self.stapel.setCurrentIndex(i)
                return
        self.stapel.setCurrentIndex(0)

    def _weiter_mit(self, danach, vorher) -> None:
        """Nach dem Ersetzen: ``danach`` ausführen. Öffnet es ein Fenster, übernimmt das den Rückweg ``vorher``; sonst gilt er hier."""
        if vorher is None:
            danach()
            return
        self._vorher_weiter = vorher
        try:
            danach()
        finally:
            if self.__dict__.get("_vorher_weiter") is vorher:           # kein Fenster hat ihn übernommen
                del self._vorher_weiter
                if vorher[1] and self.stapel.currentWidget() is vorher[0]:
                    self.hide()

    def _titel_eines_bereichs(self, fenstertitel: str):
        """Gehört das Fenster zu einem Bereich der Seitenleiste, bekommt es dessen Titelmenü „▾“."""
        schluessel = bereichszuordnung.zu_fenstertitel(fenstertitel)
        return bereichstitel(self, schluessel) if schluessel else None

    def zusatz_ersetzen(self, danach) -> None:
        """Das offene Zusatzfenster samt seinen Unterfenstern schließen und anschließend ``danach`` ausführen."""
        self._danach = danach
        self._zusatz.alle_schliessen()

    def _unterfunktion_seite(self):
        """Die Seite der offenen Unterfunktion: das Zusatzfenster, sonst der zuletzt geöffnete Bereich „Formatierung“ — oder None."""
        zusatz = getattr(self, "_zusatz", None)
        return zusatz if zusatz is not None else getattr(self, "_format_offen", None)

    def unterfunktion_titel(self) -> str:
        """Der Titel der offenen Unterfunktion (Zusatzfenster wie „Rahmen und Schattierung“ oder ein Bereich „Formatierung“) — leer, wenn keine offen ist.
        Sie bleibt offen, auch wenn man zwischendurch in einen anderen Bereich der Seitenleiste wechselt."""
        seite = self._unterfunktion_seite()
        return "" if seite is None else (seite.accessibleName() or "Formatierung")

    def unterfunktion_sichtbar(self) -> bool:
        """Steht die offene Unterfunktion gerade vorn?"""
        seite = self._unterfunktion_seite()
        return seite is not None and not self.isHidden() and self.stapel.currentWidget() is seite

    def unterfunktion_zeigen(self) -> None:
        """Zur offenen Unterfunktion zurückkehren (nach einem Abstecher in einen anderen Bereich)."""
        seite = self._unterfunktion_seite()
        if seite is not None:
            self._vorn(seite)

    def unterfunktion_schliessen(self) -> None:
        """Die offene Unterfunktion schließen, wie ihr Knopf „Schließen“ in der Titelzeile."""
        if getattr(self, "_zusatz", None) is not None:
            self._zusatz.oberste_schliessen()
        elif getattr(self, "_format_offen", None) is not None:
            self._format_schliessen()
