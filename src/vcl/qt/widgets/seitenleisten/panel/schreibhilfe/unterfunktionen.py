"""Seitenleiste, Teil Unterfunktionen: Zusatzbefehle ausführen und Unterfenster als Seiten zeigen und schließen."""
from __future__ import annotations

from vcl.qt.widgets.bausteine.zustaende.geruest.aufbau import ZusatzPanel, ausfuehren_in


class SchreibhilfeUnterfunktionen:
    def zusatz_ausfuehren(self, d) -> bool:
        """Ein Zusatzfenster als Seite hier in der Seitenleiste zeigen, solange man es bearbeitet (wie ``d.exec()``). Die Breite bleibt."""
        if getattr(self, "_zusatz", None) is not None:                       # es ist schon eines offen: das neue legt sich als Seite darüber
            return self._zusatz.unter_ausfuehren(d)
        seite = ZusatzPanel()
        seite.verfuegbar = max(300, self.width()) - 36                      # Seitenleiste ohne Ränder und Rollbalken
        seite.verfuegbar_hoehe = max(300, self.height() - 140)                      # ohne Kopf und Knopfzeile
        self._zusatz = seite
        i = self.stapel.addWidget(seite)
        vorher = (self.stapel.currentIndex(), self.isHidden())

        def zeigen() -> None:
            if self.isHidden():
                self.show()
            seite.setAccessibleName(d.windowTitle())                # der Titel steht sofort fest: die Randleiste zeigt ihn am Knopf der Unterfunktion
            self.stapel.setCurrentIndex(i)
            self.bereich_geaendert.emit(i)

        def zurueck() -> None:
            self.stapel.setCurrentIndex(vorher[0])
            self.stapel.removeWidget(seite); seite.deleteLater()
            self._zusatz = None
            if vorher[1]:
                self.hide()
            self.bereich_geaendert.emit(vorher[0])
            t = self.fenster.current_tab() if hasattr(self.fenster, "current_tab") else None
            if t is not None:
                t.editor.fokus_setzen()                                 # Fenster zu: weiterschreiben, wo man war
        return ausfuehren_in(seite, d, zeigen, zurueck)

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
            self.zeige_bereich(self.stapel.indexOf(seite))

    def unterfunktion_schliessen(self) -> None:
        """Die offene Unterfunktion schließen, wie ihr Knopf „Schließen“ in der Titelzeile."""
        if getattr(self, "_zusatz", None) is not None:
            self._zusatz.oberste_schliessen()
        elif getattr(self, "_format_offen", None) is not None:
            self._format_schliessen()
