"""Schreibhilfe ▸ Änderungen: Dokumente vergleichen und zusammenführen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.dokument import Dateifenster
from PySide6.QtWidgets import QMessageBox
from writer.funktionen import bearbeiten as _bearbeiten
import os


class PruefenVergleich:
    # ---- Sendungen --------------------------------------------------------------------------------------------
    # ---- Vergleichen und Zusammenführen ---------------------------------------------------------------------------------------
    """Befehle zum Vergleichen von Dokumenten."""
    def _fassung_laden(self, pfad: str):
        """Die Datei als Fassung beim Framework laden; → ihre Nummer (``None``, wenn sie sich nicht lesen lässt)."""
        try:
            return _bearbeiten.fassung_laden(pfad)
        except Exception as e:                                  # unlesbare Datei: melden, nicht abbrechen
            QMessageBox.warning(self.w, "Datei lesen", f"„{os.path.basename(pfad)}“ lässt sich nicht lesen:\n{e}")
            return None

    def _ergebnis_blatt(self, titel: str, ziel, page=None):
        """Öffnet das Ergebnis (``ziel``: Nummer eines Dokuments, das das Framework bereithält) in einem neuen Blatt."""
        t = self._neues_blatt(titel)
        try:
            t.editor.ansicht._befehl(lambda: _bearbeiten.ergebnis_einsetzen(t.editor.kennung, ziel))
        finally:
            _bearbeiten.ergebnis_verwerfen(ziel)
        t.editor.geaendert_setzen(True)
        return t

    def dokumenteVergleichen(self, k=None):
        """Bedienaktion »dokumente Vergleichen«."""
        t = self.w.current_tab()
        if not t:
            return
        pfad, _ = Dateifenster.getOpenFileName(self.w, "Mit welchem Dokument vergleichen?", self.w.settings.get("last_dir", os.path.expanduser("~")),
                                              "Dokumente (*.docx *.odt *.txt *.md);;Alle Dateien (*)")
        if not pfad:
            return
        andere = self._fassung_laden(pfad)
        if andere is None:
            return
        autor = os.path.splitext(os.path.basename(pfad))[0]
        ziel, st = _bearbeiten.dokumente_vergleichen(t.editor.kennung, andere, autor)
        self._ergebnis_blatt(f"Vergleich — {t.title} ↔ {autor}", ziel, t.page)
        self.w.statusBar().showMessage(
            (f"Vergleich fertig: {st['eingefuegt']} Zeichen eingefügt, {st['geloescht']} gelöscht (Überprüfen ▸ Änderungen: annehmen oder ablehnen)."
             if st["operationen"] else "Die beiden Dokumente haben denselben Text."), 9000)

    def dokumenteZusammenfuehren(self, k=None):
        """Bedienaktion »dokumente Zusammenfuehren«."""
        t = self.w.current_tab()
        if not t:
            return
        pfade, _ = Dateifenster.getOpenFileNames(self.w, "Überarbeitete Fassungen auswählen (jede Datei ist ein Autor)",
                                                self.w.settings.get("last_dir", os.path.expanduser("~")),
                                                "Dokumente (*.docx *.odt *.txt *.md);;Alle Dateien (*)")
        fassungen = []
        for p in pfade:
            d = self._fassung_laden(p)
            if d is not None:
                fassungen.append((os.path.splitext(os.path.basename(p))[0], d))
        if not fassungen:
            return
        ziel, st, konflikte = _bearbeiten.dokumente_zusammenfuehren(t.editor.kennung, fassungen)
        self._ergebnis_blatt(f"Zusammenführung — {t.title}", ziel, t.page)
        msg = f"{len(fassungen)} Fassungen zusammengeführt: {st['eingefuegt']} Zeichen eingefügt, {st['geloescht']} gelöscht."
        if konflikte:
            msg += f" {len(konflikte)} Konflikt(e) — die erste Fassung gilt."
            QMessageBox.information(self.w, "Konflikte beim Zusammenführen", "\n".join(konflikte[:30]))
        self.w.statusBar().showMessage(msg, 9000)
