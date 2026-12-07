"""Seitenleiste, Teil KI: Verbindung zum KI-Dienst, Schalter und Thema nachziehen, lokale Modelle (Ollama) erkennen."""
from __future__ import annotations

from PySide6.QtCore import QTimer


class SchreibhilfeKI:
    # ---- KI ------------------------------------------------------------------------------------
    """KI-Anbindung der Seitenleiste."""
    def verbinde_ki(self, dienst, fenster) -> None:
        """KI-Dienst verbinden."""
        self.ki, self.fenster = dienst, fenster
        self._werk_bauen()
        self.ki_korrektur.clicked.connect(lambda: fenster.befehle.tun("kiKorrektur"))            # ohne KI führt der Klick in die KI-Einstellungen
        self.ki_vorschlaege.clicked.connect(lambda: fenster.befehle.tun("kiVorschlaege"))
        self.worum.textChanged.connect(dienst.zettel)
        dienst.vorschlaege.connect(self.zeige_vorschlaege)
        dienst.hinweis.connect(self.zeige_hinweis)
        dienst.laeuft.connect(lambda an: self.ki_aktualisieren(an))
        dienst.geaendert.connect(self.ki_aktualisieren)
        self.ki_aktualisieren()
        QTimer.singleShot(300, self._ollama_pruefen)

    # ---- Verbindung mit den Optionen: was dort (oder anderswo) umgestellt wird, steht hier sofort richtig -----------------------
    def _schalter_nachziehen(self, name: str, an: bool) -> None:
        """Schalter angleichen."""
        b = self.chips.get(name)
        if b is not None and b.isChecked() != an:
            b.blockSignals(True); b.setChecked(an); b.blockSignals(False)
            b.setToolTip(b.toolTip().rsplit(" — ", 1)[0] + (" — an" if an else " — aus"))

    def _thema_nachziehen(self, name: str) -> None:
        """Themenauswahl angleichen."""
        if self.thema.currentText() != name:
            self.thema.blockSignals(True); self.thema.setCurrentText(name); self.thema.blockSignals(False)

    def ki_aktualisieren(self, laeuft: bool = False) -> None:
        """Ohne Modell steht oben auf dem Reiter KI der Weg dorthin; die Zeilen selbst bleiben bedienbar (ein Klick führt in die KI-Einstellungen)."""
        ok = self.ki.verfuegbar()
        if ok:
            ziel = self.ki.ki.schickt_nach_aussen()
            info = ("Die KI läuft auf diesem Rechner — der Text verlässt ihn nicht." if ziel is None
                    else f"Beim Drücken geht der Text an „{ziel}“ (nur nach Ihrer Zustimmung).")
            for z in self.werk["KI"].zeilen:
                z.setToolTip((z.f.hinweis + " — " if z.f.hinweis else "") + info)
            self.ki_banner.hide()
        else:
            self.ki_info.setText("Es ist noch kein KI-Modell verbunden. Ollama auf diesem Rechner geht ohne Schlüssel und ohne Geld. "
                                 "Verbinden Sie es unten unter „KI-Einstellungen“.")
            self._ki_fn = None
            self.ki_aktion.hide()                           # den Weg dorthin gibt es schon einmal: die Zeile „KI-Einstellungen“
            self.ki_banner.show()
        self.werkbank_aktualisieren()

    def _ollama_pruefen(self) -> None:
        """Im Hintergrund nach lokalem Ollama suchen."""
        from PySide6.QtCore import QRunnable, QThreadPool

        panel = self

        class _O(QRunnable):
            """Hintergrundlauf der Abfrage."""
            def run(s_):
                """Modelle abfragen."""
                try:
                    panel._ollama_gefunden.emit(list(panel.ki.ki.ollama_modelle()))
                except Exception:
                    pass
        if not hasattr(self, "_ollama_gefunden"):
            return
        QThreadPool.globalInstance().start(_O())

    def _ollama_da(self, modelle: list) -> None:
        """Gefundenes Modell verwenden."""
        if self.ki.verfuegbar() or not modelle:
            return
        m = modelle[0]
        self.ki_info.setText("Auf diesem Rechner läuft Ollama — damit gehen die Knöpfe ohne Schlüssel und ohne Geld.")
        self.ki_aktion.setText(f"{m} nehmen")
        self._ki_fn = lambda: (self.ki.konfig.setze("modell", "ollama:" + m), self.ki_aktualisieren())
        self.ki_aktion.show()
