"""Anschluss der Bereiche an die rechte Seitenleiste: öffnen, schließen und erkennen, welcher Bereich vorn steht.

Vorhandene Fenster (Formatvorlagen, Auswahl) und der Bereich „Formatierung“ werden über ihre bisherigen Befehle geöffnet;
nur die Seiten aus ``BEREICHSSEITEN`` baut die Seitenleiste selbst (beim ersten Zeigen, die Eingaben bleiben)."""
from __future__ import annotations

from writer.funktionen.seitenbereiche import bereichskatalog as k, bereichszuordnung


class SeitenleisteBereiche:
    """Öffnen der Bereiche in der Seitenleiste."""
    BEREICHSSEITEN: dict = {}                                    # Schlüssel → Klasse der Seite (setzt die Seitenleiste)

    def _bereichsseiten(self) -> dict:
        """Bereits gebaute Bereichsseiten."""
        return self.__dict__.setdefault("_bereichsseiten_", {})

    def aktueller_bereich(self) -> str:
        """Schlüssel des Bereichs, der gerade vorn steht; sonst leer."""
        if self.isHidden():
            return ""
        vorn = self.stapel.currentWidget()
        for schluessel, seite in self._bereichsseiten().items():
            if seite is vorn:
                return schluessel
        zusatz = getattr(self, "_zusatz", None)
        if vorn is zusatz and zusatz is not None:
            return bereichszuordnung.zu_fenstertitel(zusatz.accessibleName())
        return k.FORMATIERUNG if vorn is getattr(self, "_format_offen", None) and vorn is not None else ""

    def bereich_nachziehen(self) -> None:
        """Dokument, Auswahl oder Schreibmarke haben sich geändert: die sichtbare eigene Seite liest neu."""
        seite = self._bereichsseiten().get(self.aktueller_bereich())
        if seite is not None:
            seite.nachziehen()

    def unterfunktion_ist_bereich(self) -> bool:
        """Gehört die offene Unterfunktion zu einem Bereich mit eigenem Knopf? Dann braucht sie den allgemeinen Knopf nicht."""
        zusatz = getattr(self, "_zusatz", None)
        if zusatz is not None:
            return bool(bereichszuordnung.zu_fenstertitel(zusatz.accessibleName()))
        return getattr(self, "_format_offen", None) is not None

    def bereich_waehlen(self, schluessel: str) -> None:
        """Knopf der Randleiste: den Bereich öffnen; steht er schon vorn, schließt ihn der Klick."""
        if self.aktueller_bereich() != schluessel:
            self.bereich_oeffnen(schluessel)
            return
        art = bereichszuordnung.bereich(schluessel).art
        if art == k.ART_FENSTER:
            self.unterfunktion_schliessen()
        elif art == k.ART_FORMAT:
            self._format_schliessen()
        else:
            self.fenster.toggle_sidebar()

    def bereich_oeffnen(self, schluessel: str) -> None:
        """Bereich öffnen."""
        if self.aktueller_bereich() == schluessel:
            return
        zusatz = getattr(self, "_zusatz", None)
        offen = bereichszuordnung.zu_fenstertitel(zusatz.accessibleName()) if zusatz is not None else ""
        if offen == schluessel:                                  # noch offen, nur verdeckt
            if self.isHidden():
                self.fenster.toggle_sidebar()
            self.unterfunktion_zeigen()
        elif offen and zusatz.einzelseite():                     # ein anderer Bereich ist offen: erst schließen, dann den neuen zeigen
            self.zusatz_ersetzen(lambda: self.bereich_oeffnen(schluessel))
        else:
            self._bereich_zeigen(bereichszuordnung.bereich(schluessel))

    def _bereich_zeigen(self, bereich) -> None:
        """Bereich anzeigen."""
        if self.isHidden():
            self.fenster.toggle_sidebar()
        if bereich.art == k.ART_FENSTER:
            self.fenster.befehle.tun(bereich.befehl)             # wartet, solange das Fenster offen ist
        elif bereich.art == k.ART_FORMAT:
            self.fenster.formatierung_seitenleiste()             # markiertes Objekt: seine Formatierung …
            if self.aktueller_bereich() != k.FORMATIERUNG:
                self.fenster.texteffekte_seitenleiste()          # … sonst die des Textes
        else:
            seite = self._bereichsseiten().get(bereich.schluessel)
            if seite is None:
                seite = self.BEREICHSSEITEN[bereich.schluessel](self.fenster, self)
                self._bereichsseiten()[bereich.schluessel] = seite
                self.stapel.addWidget(seite)
            seite.aktualisieren()
            self.zeige_bereich(self.stapel.indexOf(seite))
