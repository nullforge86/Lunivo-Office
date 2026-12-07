"""Ki einstellungen panels hilfen: aus dem früheren Modul „ki_einstellungen_panels“ herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import QObject, QRunnable, QThreadPool, Signal
from PySide6.QtWidgets import QSizePolicy, QLabel, QMessageBox, QPushButton, QWidget
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_KNOPF_GROSS
from writer.funktionen import ki as argos


class _NetzLauf(QRunnable):
    """Ein Netzaufruf der Sprachpakete im Hintergrund; das Ergebnis kommt als Signal zurück."""

    def __init__(self, sender, funktion, *args):
        """Baut _NetzLauf auf."""
        super().__init__()
        self.sender, self.funktion, self.args = sender, funktion, args

    def run(self) -> None:
        """Netzabfrage ausführen und das Ergebnis melden."""
        try:
            erg = self.funktion(*self.args)
        except Exception as e:                     # nie den Thread mit Ausnahme beenden
            erg = {"fehler": str(e)}
        try:
            self.sender.fertig.emit(erg)
        except RuntimeError:                       # Fenster schon geschlossen
            pass


class _NetzSender(QObject):
    """Signale der Netzabfragen."""
    fertig = Signal(object)


class OfflineSprachen(QWidget):
    """„Offline-Sprachen“: installierte Richtungen der lokalen Übersetzung und das Nachladen weiterer Sprachpakete (nur auf Klick, im Hintergrund)."""

    def __init__(self):
        """Baut OfflineSprachen auf."""
        super().__init__()
        self._pool = QThreadPool(self)
        self._sender = _NetzSender(self)
        self._sender.fertig.connect(self._ergebnis)
        self._modus = ""
        self._ziel: tuple[str, str] | None = None
        v = _spalte("standard", self)
        self.installiert = QLabel(); self.installiert.setWordWrap(True)
        v.addWidget(self.installiert)
        self.laden = knopf("gross", "Weitere Sprachen laden …")
        self.laden.clicked.connect(self._verfuegbare_holen)
        fl = FlussLayout(6); fl.addWidget(self.laden); v.addLayout(fl)
        self.stand = QLabel(); self.stand.setWordWrap(True); hinweis_stil(self.stand); v.addWidget(self.stand)
        self.auswahl = QWidget(); self._av = _spalte("standard", self.auswahl)
        self.auswahl.setVisible(False)
        v.addWidget(self.auswahl)
        self.aktualisieren()

    def aktualisieren(self) -> None:
        """Installierte Sprachpakete anzeigen."""
        r = argos.argos_installierte_richtungen()                       # lokal, kein Netz
        self.installiert.setText("Installiert: " + ", ".join(x.name for x in r) if r else
                                 "Keine Sprachpakete gefunden. Deutsch ↔ Englisch gehört zum Programm; weitere Sprachen laden Sie bei Bedarf.")

    def _sperren(self, an: bool) -> None:
        """Bedienung während einer Abfrage sperren."""
        self.laden.setEnabled(not an)
        for b in self.auswahl.findChildren(QPushButton):
            b.setEnabled(not an)

    def _verfuegbare_holen(self) -> None:
        """Verfügbare Sprachpakete abfragen."""
        self._modus = "liste"; self._sperren(True)
        self.stand.setText("Verfügbare Sprachen werden aus dem Internet abgefragt …")
        self._pool.start(_NetzLauf(self._sender, argos.argos_verfuegbare_richtungen))

    def _herunterladen(self, von: str, nach: str, name: str, mb) -> None:
        """Sprachpaket nach Rückfrage laden."""
        gr = f" (ca. {mb} MB)" if mb else ""
        if QMessageBox.question(self, "Sprachpaket laden", f"„{name}“{gr} jetzt aus dem Internet herunterladen und installieren?") != QMessageBox.Yes:
            return
        self._modus = "paket"; self._ziel = (von, nach); self._sperren(True)
        self.stand.setText(f"„{name}“ wird geladen und installiert … Das kann etwas dauern.")
        self._pool.start(_NetzLauf(self._sender, argos.argos_richtung_installieren, von, nach))

    def _ergebnis(self, erg) -> None:
        """``erg``: die Sprachpakete des Dienstes; scheitert der Hintergrundlauf selbst, das Wörterbuch ``{"fehler": …}`` von ``_NetzLauf``."""
        self._sperren(False)
        fehler = erg["fehler"] if isinstance(erg, dict) else erg.fehler
        if fehler:
            self.stand.setText(fehler)
            return
        if self._modus == "paket":
            self.stand.setText(f"Fertig: „{erg.name}“ ist jetzt offline verfügbar.")
            self.aktualisieren()
            self._ziel = None
            self._verfuegbare_holen()                            # Liste ohne das neue Paket
            return
        while self._av.count():
            w = self._av.takeAt(0).widget()
            if w is not None:
                w.setParent(None); w.deleteLater()
        liste = erg.richtungen
        self.stand.setText("Wählen Sie eine Sprache zum Herunterladen." if liste else "Es gibt keine weiteren Sprachpakete.")
        for r in liste:
            mb = r.groesse_mb
            b = knopf("standard", f"{r.name}" + (f" · {mb} MB" if mb else "") + "  –  Herunterladen")
            b.setMinimumHeight(HOEHE_KNOPF_GROSS); b.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            b.clicked.connect(lambda _=False, r=r: self._herunterladen(r.von, r.nach, r.name, r.groesse_mb))
            self._av.addWidget(b)
        self.auswahl.setVisible(bool(liste))
