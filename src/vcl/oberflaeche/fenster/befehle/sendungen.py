"""Band „Sendungen“: Umschlag, Etiketten und Seriendruck."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from vcl.oberflaeche.widgets.dialoge.sendungen import EtikettenDialog, RegelDialog, SeriendruckDialog, UmschlagDialog
from PySide6.QtWidgets import QMessageBox
from writer.funktionen import bearbeiten as _bearbeiten
import writer.serienbriefwerkzeuge.band as sendungen
from writer.anbindung import tabelle_lesen


class PruefenSendungen:
    """Befehle für Umschläge, Etiketten und Seriendruck."""
    def _neues_blatt(self, titel: str):
        """Neues Dokument mit dem Titel anlegen."""
        self.w.new_document()
        t = self.w.current_tab()
        t.title = titel
        self.w._update_tab_titles()
        return t

    def umschlag(self, k=None):
        """Bedienaktion »umschlag«."""
        b = self.w.benutzerdaten()
        absender = "\n".join(x for x in (b["name"], b["strasse"], b["plz_ort"]) if x)
        d = UmschlagDialog(self.w, absender)
        if d.exec():
            t = self._neues_blatt("Umschlag")
            sendungen.umschlag_aufbauen(t.editor.kennung, d.format.currentText(), d.absender.toPlainText(), d.empfaenger.toPlainText())
            self.w.statusBar().showMessage(f"Umschlag im Format {d.format.currentText()} angelegt.", 5000)

    def umschlaege(self, k=None):
        """„Umschläge …“: die Seite der rechten Seitenleiste."""
        if self.w.sidebar.isHidden():
            self.w.toggle_sidebar()
        self.w.sidebar.zeige_umschlag()

    def etiketten(self, k=None):
        """Bedienaktion »etiketten«."""
        d = EtikettenDialog(self.w)
        if d.exec():
            t = self._neues_blatt("Etiketten")
            sendungen.etiketten_aufbauen(t.editor.kennung, d.bogen.currentText(), d.text.toPlainText(), d.gleich.currentIndex() == 0)
            self.w.statusBar().showMessage("Bogen angelegt.", 5000)

    def seriendruckfeld(self, k=None):
        """Bedienaktion »seriendruckfeld«."""
        if self.ed:
            n, ok = EingabeFenster.getText(self.w, "Seriendruckfeld", "Feldname (muss in der Kopfzeile der Empfängerliste stehen):", text="Name")
            if ok and n.strip():
                sendungen.seriendruckfeld_einfuegen(self.ed.kennung, n.strip().replace("{", "").replace("}", ""))

    def adressblock(self, k=None):
        """Bedienaktion »adressblock«."""
        if self.ed:
            namen = {"Adressblock (Name, Straße, Ort)": "adresse", "Grußzeile (Anrede + Name)": "gruss", "Adressblock und Grußzeile": "beides"}
            n, ok = EingabeFenster.getItem(self.w, "Adressblock und Grußzeile", "Einfügen:", list(namen), 0, False)
            if ok:
                sendungen.adressblock_einfuegen(self.ed.kennung, namen[n])

    def seriendruckregel(self, k=None):
        """Bedienaktion »seriendruckregel«."""
        if self.ed:
            d = RegelDialog(self.w)
            if d.exec() and d.feld.text().strip():
                sendungen.seriendruckregel_einfuegen(self.ed.kennung, d.feld.text().strip(), d.wert.text().strip(), d.dann.text(), d.sonst.text())

    def seriendruck(self, k=None):
        """Bedienaktion »seriendruck«."""
        if not self.ed:
            return
        d = SeriendruckDialog(self.w, list(sendungen.seriendruckfelder_im_text(self.ed.kennung)), self.w.settings.get("serien/liste", ""))
        if not d.exec():
            return
        tab = tabelle_lesen(d.daten.toPlainText())
        if not tab:
            QMessageBox.information(self.w, "Seriendruck", "Dafür braucht es eine Kopfzeile und mindestens einen Empfänger.")
            return
        self.w.settings.set("serien/liste", d.daten.toPlainText())
        titel = self.w.current_tab().title
        ziel, n = _bearbeiten.serienbrief_erzeugen(self.ed.kennung, tab[1])
        t = self._ergebnis_blatt(titel + " — Seriendruck", ziel)
        self.w.statusBar().showMessage(f"{n} Briefe erzeugt (neues Dokument; die Vorlage bleibt unverändert).", 6000)
