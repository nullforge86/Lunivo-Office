"""Befehle: Datei, Vorlagen, Schutz."""
from __future__ import annotations

import os
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from PySide6.QtWidgets import QLineEdit, QMenu, QMessageBox
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class DateiBefehle:
    """Befehle des Bandes: Datei, Vorlagen, Schutz. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""


    # ---- Datei (☰-Menü und Schnellzugriff) ----------------------------------------------------------------
    def zuletztOeffnen(self, pfad):
        """Zuletzt verwendete Datei öffnen."""
        if pfad:                                          # ohne Pfad (leerer Aufruf) gibt es nichts zu öffnen
            self.w.open_path(pfad)


    def zuletztEntfernen(self, pfad):
        """Datei aus der Liste der zuletzt verwendeten nehmen."""
        self.w.settings.remove_recent(pfad)


    def optionen(self, k=None):
        """Bedienaktion »optionen«."""
        self.w.show_options()


    def fensterWaehlen(self, tab):
        """Zum Dokumentreiter wechseln."""
        self.w.docs.setCurrentWidget(tab)


    def neu(self, k=None):
        """Bedienaktion »neu«."""
        self.w.new_document()

    def oeffnen(self, k=None):
        """Bedienaktion »oeffnen«."""
        self.w.open_dialog()

    def speichern(self, k=None):
        """Bedienaktion »speichern«."""
        self.w.save()

    def speichernUnter(self, k=None):
        """Bedienaktion »speichern Unter«."""
        self.w.save_as()

    def w_speichernAls(self, k=None, ext=".docx"):
        """Bedienaktion »w speichern Als«."""
        self.w.save_as_format(ext)

    def speichernPdf(self, k=None):
        """Bedienaktion »speichern Pdf«."""
        self.w.export_pdf_dialog()

    def drucken(self, k=None):
        """Bedienaktion »drucken«."""
        self.w.print_dialog()

    def vorschau(self, k=None):
        """Bedienaktion »vorschau«."""
        self.w.print_preview()

    def eigenschaften(self, k=None):
        """Bedienaktion »eigenschaften«."""
        self.w.show_info()

    def umbenennen(self, k=None):
        """Bedienaktion »umbenennen«."""
        self.w.rename_document()

    def schliessen(self, k=None):
        """Bedienaktion »schliessen«."""
        self.w.close_tab(self.w.docs.currentIndex())

    def beenden(self, k=None):
        """Bedienaktion »beenden«."""
        self.w.close()

    def ueber(self, k=None):
        """Bedienaktion »ueber«."""
        self.w.about()

    def rueckgaengig(self, k=None):
        """Bedienaktion »rueckgaengig«."""
        kf = self.ed._kf() if self.ed else None
        if kf is not None: kf.rueckgaengig()
        elif self.ed: self.ed.rueckgaengig()

    def wiederholen(self, k=None):
        """Bedienaktion »wiederholen«."""
        kf = self.ed._kf() if self.ed else None
        if kf is not None: kf.wiederholen()
        elif self.ed: self.ed.wiederholen()


    # ---- Datei: Vorlagen, Schutz, Bildexport ---------------------------------------------------------------------
    def neuAusVorlage(self, k=None):
        """Bedienaktion »neu Aus Vorlage«."""
        self.w.neu_aus_vorlage()

    def vorlagenDurchsuchen(self, k=None):
        """Bedienaktion »vorlagen Durchsuchen«."""
        self.w.neu_aus_vorlage()


    def dokumentSchuetzen(self, k=None):
        """Bedienaktion »dokument Schuetzen«."""
        t = self.w.current_tab()
        if not t:
            return
        wahl = ["Kennwort zum Öffnen setzen / ändern …", "Kennwort entfernen", "Bearbeitung sperren / freigeben"]
        n, ok = EingabeFenster.getItem(self.w, "Dokument schützen", "Was soll geschehen?", wahl, 0, False)
        if not ok:
            return
        if n == wahl[2]:
            self.w.toggle_sperre()
        elif n == wahl[1]:
            t.meta.pop("kennwort", None); t.editor.geaendert_setzen(True)
            self.w.statusBar().showMessage("Kennwort entfernt — gilt ab dem nächsten Speichern.", 5000)
        else:
            a, ok = EingabeFenster.getText(self.w, "Kennwort", "Neues Kennwort:", kennwort=True)
            if ok and a:
                b, ok = EingabeFenster.getText(self.w, "Kennwort", "Zur Bestätigung noch einmal:", kennwort=True)
                if ok and a == b:
                    t.meta["kennwort"] = a; t.editor.geaendert_setzen(True)
                    self.w.statusBar().showMessage("Das Dokument wird beim Speichern verschlüsselt (DOCX).", 5000)
                elif ok:
                    QMessageBox.information(self.w, "Kennwort", "Die Eingaben stimmen nicht überein.")


    def exportierenPng(self, k=None):
        """Öffnet den Bildexport in der rechten Spalte des Datei-Menüs."""
        if self.w.current_tab():
            self.w.backstage_oeffnen("bild")


    # ==== Datei (Reiter) =======================================================================================================
    def kopieSpeichern(self, k=None):
        """Bedienaktion »kopie Speichern«."""
        self.w.save_copy()

    def exportierenDocx(self, k=None):
        """Bedienaktion »exportieren Docx«."""
        self.w.export_as(".docx")

    def exportierenOdt(self, k=None):
        """Bedienaktion »exportieren Odt«."""
        self.w.export_as(".odt")

    def exportierenTxt(self, k=None):
        """Bedienaktion »exportieren Txt«."""
        self.w.export_as(".txt")

    def druckerWaehlen(self, k=None):
        """Bedienaktion »drucker Waehlen«."""
        self.w.print_dialog()


    def menue_zuletzt(self):
        """Menü der zuletzt verwendeten Dateien."""
        m = MenueListe()
        items = self.w.settings.recent()
        if not items:
            m.eintrag("(keine)", aktiv=False)
        for pfad in items:
            m.eintrag(os.path.basename(pfad), lambda p=pfad: self.w.open_path(p), tip=pfad)
        return m
