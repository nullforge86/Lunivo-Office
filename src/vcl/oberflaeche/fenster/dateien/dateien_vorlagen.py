"""Vorlagen und Wiederherstellung des Hauptfensters."""
from __future__ import annotations

import os
from datetime import datetime

from PySide6.QtWidgets import QMessageBox

from writer.werte import Dateifehler
from writer.anbindung import save_filters
import writer.hauptfenster as dokumente
from vcl.oberflaeche.widgets.dialoge.dokument import speicherort_waehlen
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import DocumentTab
from writer.anbindung import vorlagen_ordner_pfad


class DateienVorlagenBaustein:
    """Methoden für Dokumentvorlagen und Wiederherstellung."""

    # ==== Vorlagen ==================================================================
    def benutzerdaten(self) -> dict:
        """Name und Anschrift des Benutzers aus den Einstellungen."""
        g = self.settings.get
        return {k: g(f"benutzer/{k}", "") or "" for k in ("name", "initialen", "strasse", "plz_ort", "ort", "telefon", "mail")}


    def neu_aus_vorlage(self):
        """Die Seite „Neu“ im Menü: alle Vorlagen als Blätter mit Vorschau."""
        self.backstage_oeffnen("vorlage")


    def neu_aus_wahl(self, art: str, wert) -> None:
        """Legt ein neues Dokument nach der Wahl auf der Seite „Neu“ an: leer, ein Gerüst oder eine Abschrift einer Vorlagendatei."""
        if art == "leer":
            self.new_document()
        elif art == "geruest":
            from PySide6.QtCore import QDate, QLocale
            self.new_document()
            t = self.current_tab()
            t.title = wert["name"]
            self._update_tab_titles()
            t.editor.geruest_aufbauen(wert["zeilen"], self.benutzerdaten(), QLocale("de_DE").toString(QDate.currentDate(), "d. MMMM yyyy"))
        else:
            try:
                geoeffnet = dokumente.oeffnen_datei(wert)
            except Dateifehler as e:
                QMessageBox.warning(self, "Vorlage", str(e)); return
            tab = DocumentTab(geoeffnet.kennung, None, title=os.path.splitext(os.path.basename(wert))[0])
            self._add_tab(tab)
            tab.editor.geaendert_setzen(True)
            self._zeige_hinweise(geoeffnet.hinweise, "Hinweise zur Vorlage", "beim Öffnen")


    def als_vorlage_speichern(self, ordner: str | None = None):
        """Legt das Blatt als Vorlage ab: im Vorlagenordner oder (``ordner``) in einer seiner Rubriken."""
        t = self.current_tab()
        if not t:
            return
        ordner = ordner or vorlagen_ordner_pfad(self.settings)
        os.makedirs(ordner, exist_ok=True)
        wahl = speicherort_waehlen(self, "Als Vorlage speichern", os.path.join(ordner, os.path.splitext(t.title)[0] + ".docx"),
                                   [(".docx", save_filters()[".docx"])], ".docx")
        if wahl:
            self._write(t, wahl[0], mark_saved=False)


    # ==== Wiederherstellung ================================================================
    def autosave_now(self):
        """Offene Dokumente zur Wiederherstellung sichern."""
        self.dokumente.sichern([(t.editor.kennung, t.editor.abschnitt_nr(), t.meta, t.token, t.path or "", t.title)
                                for t in self._doc_tabs() if t.is_modified()])


    def offer_recovery(self):
        """Gesicherte Dokumente zur Wiederherstellung anbieten."""
        open_tokens = {t.token for t in self._doc_tabs()}
        entries = self.dokumente.wiederherstellbar(open_tokens)
        if not entries:
            return
        names = "\n".join(f"• {e.title} ({datetime.fromtimestamp(e.saved_at):%d.%m.%Y %H:%M})" for e in entries)
        box = QMessageBox(QMessageBox.Question, "Wiederherstellung",
                          f"Lunivo Writer wurde nicht ordnungsgemäß beendet. Gesicherte Dokumente:\n\n{names}\n\n"
                          "Wiederherstellen?", QMessageBox.Yes | QMessageBox.No, self)
        box.button(QMessageBox.Yes).setText("Wiederherstellen"); box.button(QMessageBox.No).setText("Verwerfen")
        if box.exec() == QMessageBox.Yes:
            for e in entries:
                try:
                    geoeffnet = dokumente.oeffnen_datei(e.docx_path)
                except Dateifehler:
                    continue
                tab = DocumentTab(geoeffnet.kennung, None, title=f"Wiederhergestellt – {e.title}")
                tab.token = e.token
                tab.editor.geaendert_setzen(True)
                self._add_tab(tab)
        else:
            for e in entries:
                self.dokumente.verwerfen(e.token)
